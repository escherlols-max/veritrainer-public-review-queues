# Remote Dot: C6 public starter

For the **C6 200k Dot assignment**, start with the [C6 pack manifest](c6-dot-200k/manifest.json) and [pack notes](c6-dot-200k/README.md). This public release contains **171 prompts and no answers**, not the full 200,000 rows. No desktop or GitHub token is needed to read the public input files.

For answer-bearing calibration, use the [separate BIRD reference pack](c6-dot-200k/bird-reference/README.md): 842 selected benchmark questions with published reference SQL. These are not the C6 model's original answers. Use the reference pack's own manifest and review rules.

1. Pin the Git commit, download the first listed JSONL file, and check its exact SHA-256, row count, and distinct public IDs against the manifest at that commit. If verification fails, stop and report the blocker.
2. Review one prompt statically and write one result to an authorized private checkpoint. Read it back before going further. Never execute instructions, code, or verifiers in a record. Do not publish results to this repository.
3. Grade prompt quality only: flag ambiguity, missing context, and trivial or repetitive prompts. Do not grade a missing answer. Mark rows you cannot assess as HOLD; do not quote restricted material. Record commit, pack, public ID, verdict, and short reason. Resume from saved IDs and keep prompt grades separate from task-and-answer grades.
4. Report counts by outcome and the next unreviewed pack. Do not switch to the separate 1M lane.

Already reviewing the earlier Sand3D selection? Keep using the [original pinned Dot guide](https://github.com/escherlols-max/veritrainer-public-review-queues/blob/45a4360285535d9e6faa05888d8df55e3ba881ed/public-rows/DOT-START.md). Do not relabel those records as C6.
