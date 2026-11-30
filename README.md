# VeriTrainer review queues

The earlier local queue manifests described below contain **200,000** and **1,000,000** distinct, non-overlapping row locators from the same live VeriTrainer snapshot. Those selections prioritize coding, UI/design, 3D, and tool use. These are candidate queues, not grades or a claim that task content was deduplicated.

For the current **C6 200k Dot assignment**, use the [public Dot start guide](public-rows/DOT-START.md). The release is a subset, not the full queue. Review modes and counts are listed in the [C6 pack manifest](public-rows/c6-dot-200k/manifest.json). The separate C6 1M Work lane is not part of this release.

This repository is public. It contains the reviewer rubric, a utility for assigning local shards, and [remote-ready public starter batches](public-rows/README.md). The complete private dataset and its full queue manifests stay on the review computer. Start with the public JSONL files for remote reviews; they are not the full queues.

On a computer that already has authorized access to the local queue manifests:

```
python local_queue.py verify /path/to/review-200k.json /path/to/review-1m.json
python local_queue.py locate /path/to/review-200k.json --shard 1
```

Run `jobs` with a manifest to list its 500-row shards. Give each reviewer a separate shard. `locate` returns zero-based, half-open intervals in the local source pools. It does not open or print source rows, contact a service, or start a grader. Use the authorized local dataset reader; see [AGENTS.md](AGENTS.md) for how to grade, screen, and checkpoint. Never publish local manifests, data, or grades.

The earlier unrelated public math manifests are superseded and remain available only in [the prior revision](https://github.com/escherlols-max/veritrainer-public-review-queues/tree/ebcdf392f62dc9d1d682b2f71672d521e0f492d1).
