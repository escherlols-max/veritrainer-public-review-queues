import argparse,bisect,hashlib,json,re,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SHARD=500
EXPECTED={"review-200k":200000,"review-1m":1000000}
META={
"review-200k":("nvidia/OpenMathReasoning","d3d08664755704f422af97d43a7ff0ded4bd95df","cot"),
"review-1m":("nvidia/Nemotron-PrismMath","8a35a0602167ad1f1ec9d6db5e72281e486738a7","train")}
def plan(name):
    m=json.loads((ROOT/(name+".json")).read_text(encoding="utf-8"))
    assert (m["publisher_dataset"],m["revision"],m["split"])==META[name]
    assert m["candidates"]==EXPECTED[name] and m["publisher_license"]=="CC-BY-4.0"
    files=set();cursor=0
    for r in m["ranges"]:
        assert re.fullmatch(r"data/[a-z]+-\d+-of-\d+\.parquet",r["file"])
        assert re.fullmatch(r"[a-f0-9]{64}",r["file_sha256"]) and r["file_bytes"]>0
        assert r["file"] not in files and r["queue_start"]==cursor and r["row_start"]==0
        assert 0<r["row_stop_exclusive"]<=r["publisher_file_rows"]
        cursor+=r["row_stop_exclusive"]; assert r["queue_stop_exclusive"]==cursor
        files.add(r["file"])
    assert cursor==EXPECTED[name]
    return m
def local(m,r,cache,fetch):
    f=cache/m["revision"]/r["file"]
    if not f.is_file():
        if not fetch: raise SystemExit(f"Missing pinned publisher file: {f}; use --fetch only if you intend to download it.")
        f.parent.mkdir(parents=True,exist_ok=True)
        tmp=f.with_suffix(".download")
        url=f"https://huggingface.co/datasets/{m['publisher_dataset']}/resolve/{m['revision']}/{r['file']}"
        with urllib.request.urlopen(url,timeout=60) as src, tmp.open("xb") as out:
            n=0;h=hashlib.sha256()
            for b in iter(lambda:src.read(1024*1024),b""):
                n+=len(b)
                if n>r["file_bytes"]: raise SystemExit("Publisher file exceeds pinned size")
                h.update(b);out.write(b)
        if n!=r["file_bytes"] or h.hexdigest()!=r["file_sha256"]: raise SystemExit("Publisher download did not verify")
        tmp.replace(f)
    with f.open("rb") as fd:
        if f.stat().st_size!=r["file_bytes"] or hashlib.file_digest(fd,"sha256").hexdigest()!=r["file_sha256"]:
            raise SystemExit("Local publisher file did not verify")
    return f
def read_page(p):
    import pyarrow.parquet as pq
    m=plan(p.queue);n=m["candidates"]
    if p.shard<1 or p.start<1 or not 1<=p.count<=16 or p.start+p.count-1>SHARD:
        raise SystemExit("Invalid shard/page range")
    start=(p.shard-1)*SHARD+p.start-1; stop=start+p.count
    if stop>n: raise SystemExit("Range exceeds queue")
    cut=0
    screen=re.compile(r"(?i)-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----|\b(?:AKIA|ASIA)[0-9A-Z]{16}\b|\b(?:reverse shell|exploit chain|credential theft|bioweapon|weapon design)\b|[a-z0-9_.+-]+@[a-z0-9.-]+\.[a-z]{2,}")
    for r in m["ranges"]:
        lo=max(start,r["queue_start"]);hi=min(stop,r["queue_stop_exclusive"])
        if lo>=hi: continue
        path=local(m,r,Path(p.cache),p.fetch)
        pf=pq.ParquetFile(path)
        if pf.metadata.num_rows!=r["publisher_file_rows"]: raise SystemExit("Row count mismatch")
        pos=0
        for i in range(pf.metadata.num_row_groups):
            end=pos+pf.metadata.row_group(i).num_rows
            a=max(lo-r["queue_start"],pos);b=min(hi-r["queue_start"],end)
            if a<b:
                vals=pf.read_row_group(i,columns=m["columns"]).slice(a-pos,b-a).to_pylist()
                for j,v in enumerate(vals,a):
                    out={"row_id":f"{p.queue}:{r['file']}:{j}","queue":p.queue,"shard":p.shard,"position":r["queue_start"]+j+1}
                    raw=json.dumps(v,ensure_ascii=True,separators=(",",":"))
                    if screen.search(raw): out.update(status="HOLD",reason="Precautionary content screen")
                    elif len(raw)>90000 or cut+len(raw)>110000: out.update(status="HOLD",reason="Page too large; retry with fewer rows")
                    else: out.update(status="READY",row=v);cut+=len(raw)
                    print(json.dumps(out,ensure_ascii=True,separators=(",",":")))
            pos=end
            if pos>=hi-r["queue_start"]: break
def main():
    a=argparse.ArgumentParser()
    c=a.add_subparsers(dest="cmd",required=True);c.add_parser("verify")
    j=c.add_parser("jobs");j.add_argument("queue",choices=EXPECTED)
    r=c.add_parser("read");r.add_argument("queue",choices=EXPECTED);r.add_argument("--shard",required=True,type=int);r.add_argument("--start",type=int,default=1);r.add_argument("--count",type=int,default=1);r.add_argument("--cache",default="cache");r.add_argument("--fetch",action="store_true")
    p=a.parse_args()
    if p.cmd=="read": return read_page(p)
    if p.cmd=="verify":
        for q in EXPECTED:
            m=plan(q); print(f"{q}: {m['candidates']} distinct pinned locators in {len(m['ranges'])} file ranges")
        assert len(set((a,b,c) for a,b,c in META.values()))==len(META)
    if p.cmd=="jobs":
        n=plan(p.queue)["candidates"]
        for begin in range(0,n,SHARD):
            print(json.dumps({"queue":p.queue,"shard":begin//SHARD+1,"rows":min(n-begin,SHARD)}))
if __name__=="__main__": main()
