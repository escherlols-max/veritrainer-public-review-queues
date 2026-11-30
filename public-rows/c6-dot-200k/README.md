# C6 Dot 200k: remote public batches

This directory is separate from the earlier Sand3D starter. It contains exact publisher prompt and public ID projections from selected VeriTrainer C6 Dot records, not the complete queue.

## Xiaomi MiMo web-design (171 prompts)

- [Pack manifest](manifest.json) lists the two packs, counts, and SHA-256 checksums. Pinned source: [XiaomiMiMo/MiMo-V2.6-RL-oss, webdev.parquet](https://huggingface.co/datasets/XiaomiMiMo/MiMo-V2.6-RL-oss/resolve/e8e81e4945270b6212204bad99de1e598f7fb077/webdev.parquet), published by Xiaomi MiMo under [Apache 2.0](../LICENSE-Apache-2.0.txt).
- The projections omit environment, answer, verifier, account, and local queue fields. The matched upstream records do not provide answer text. The second pack is a conservative static-design subset, not all source matches.
- Verify a file checksum and checkpoint one private result before continuing. Review prompt quality only: flag underspecified or repetitive tasks; never mark a missing answer wrong or execute a verifier or row instruction. Keep results private and separate from code-answer grades.

The source match found 2,093 selected C6 rows; 171 are published here. The 1M Work queue is out of scope.
