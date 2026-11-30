# VeriTrainer public review queues

Two separate public-source queues for quality grading. They total **1,200,000 candidate rows**, not completed grades. No private VeriTrainer data, raw row text, or reviewer results are stored in Git.

| Queue | Candidates | Publisher source |
| --- | ---: | --- |
| `review-200k` | 200,000 | [NVIDIA OpenMathReasoning, CoT split](https://huggingface.co/datasets/nvidia/OpenMathReasoning/tree/d3d08664755704f422af97d43a7ff0ded4bd95df) |
| `review-1m` | 1,000,000 | [NVIDIA Nemotron-PrismMath, train split](https://huggingface.co/datasets/nvidia/Nemotron-PrismMath/tree/8a35a0602167ad1f1ec9d6db5e72281e486738a7) |

The two queues use different publisher datasets and do not share any row locators. This does not assert that independently published problems or near-duplicates cannot overlap. Within each queue the same source locator never repeats. These are fresh public queues, not an export of the original VeriTrainer corpus or the prior 100k pilot.

Start with the 200k queue. Give each model a different 500-row shard (`python review_queue.py jobs review-200k`), then page by one-based position inside that shard:

```
python review_queue.py verify
python review_queue.py read review-200k --shard 1 --start 1 --count 1 --cache /path/to/publisher-files
```

The optional `--fetch` flag downloads the one pinned Parquet file that is needed for a page if not already cached. You need Python 3.11+ and PyArrow only for reading. The manifests give each Parquet file's public pinned path, byte length, SHA-256, and verified row count. Queue position and shard indexes are 1-based in commands; Parquet file row ranges in the manifest are 0-based and half-open. The reader verifies hashes and treats content as inert text. A hold or partial isn't a grade.

Both data sources are published by NVIDIA under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution and immutable links are in the table. References are a selection from the indicated releases; no row content is modified or relicensed. See [AGENTS.md](AGENTS.md) for the review rubric and checkpoint format.
