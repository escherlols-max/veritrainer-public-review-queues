"""Validate or assign VeriTrainer locator-only queues. No row data or network use."""
import argparse,itertools,json,re
from pathlib import Path

EXPECTED={"review-200k":200000,"review-1m":1000000}
def integer(v): return type(v) is int
def read(path):
 m=json.loads(Path(path).read_text(encoding="utf-8"))
 q=m["queue"]
 if (q not in EXPECTED or m["rows"]!=EXPECTED[q] or m["local_only"] is not True
     or m["shard_size"]!=500 or m["row_base"]!=0 or m["interval"]!="half-open"
     or not re.fullmatch(r"[a-f0-9]{64}",m["catalogue_sha256"])):
  raise ValueError("invalid local queue manifest")
 end=0; pools=set()
 for x in m["ranges"]:
  name=x["pool"]
  nums=[x[k] for k in ("start","stop","source_rows","source_bytes","queue_start","queue_stop")]
  if (not re.fullmatch(r"[A-Za-z0-9_.-]+\.jsonl\.gz",name) or name in pools
      or not all(map(integer,nums)) or not 0<=x["start"]<x["stop"]<=x["source_rows"]
      or x["source_bytes"]<=0 or not re.fullmatch(r"[a-f0-9]{64}",x["source_sha256"])
      or x["queue_start"]!=end or x["queue_stop"]!=end+x["stop"]-x["start"]):
   raise ValueError("invalid or overlapping source range")
  end=x["queue_stop"];pools.add(name)
 if end!=m["rows"]: raise ValueError("incorrect total")
 return m

def main():
 p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="op",required=True)
 v=s.add_parser("verify");v.add_argument("manifests",nargs="+")
 j=s.add_parser("jobs");j.add_argument("manifest")
 l=s.add_parser("locate");l.add_argument("manifest");l.add_argument("--shard",required=True,type=int)
 a=p.parse_args()
 if a.op=="verify":
  mm=list(map(read,a.manifests))
  if len({m["queue"] for m in mm})!=len(mm) or len({m["catalogue_sha256"] for m in mm})!=1:
   raise ValueError("queues must be distinct and bound to the same catalogue")
  names=[x["pool"] for m in mm for x in m["ranges"]]
  if len(set(names))!=len(names): raise ValueError("source pools overlap")
  print(json.dumps({"queues":[{"queue":m["queue"],"rows":m["rows"],"shards":m["rows"]//500} for m in mm]}))
  return
 m=read(a.manifest)
 if a.op=="jobs":
  for i in range(0,m["rows"],500):
   print(json.dumps({"queue":m["queue"],"shard":i//500+1,"row_count":min(500,m["rows"]-i)}))
  return
 if not 1<=a.shard<=m["rows"]//500: p.error("shard out of bounds")
 start=(a.shard-1)*500;end=start+500; result=[]
 for x in m["ranges"]:
  lo=max(start,x["queue_start"]);hi=min(end,x["queue_stop"])
  if lo<hi:
   result.append({"pool":x["pool"],"sha256":x["source_sha256"],"start":x["start"]+lo-x["queue_start"],"stop":x["start"]+hi-x["queue_start"]})
 if sum(x["stop"]-x["start"] for x in result)!=500: raise ValueError("incomplete shard")
 print(json.dumps({"queue":m["queue"],"shard":a.shard,"row_base":0,"ranges":result}))
if __name__=="__main__": main()
