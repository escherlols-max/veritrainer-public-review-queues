# BIRD SQL reference pairs for C6

842 public training benchmark questions with reference SQL, selected by exact match to the question and benchmark reference fields of the C6 Dot queue. These are **reference answers**, not the C6 model's generated final answers, and they are not pregraded.

Source: The BIRD Team, [BIRD23 Train Filtered, pinned revision](https://huggingface.co/datasets/birdsql/bird23-train-filtered/tree/4068469807b255fcfc0816bdd520946fe460d256), derived from [BIRD-SQL](https://bird-bench.github.io/) by Jinyang Li and coauthors. Licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The projection preserves the publisher's question, evidence, database label, and reference SQL; rows were selected, stable public IDs added, and other fields omitted. No database contents, schemas, model traces or local IDs are included.

Read the [manifest](manifest.json), verify each file's checksum, and review statically. Ask whether the SQL addresses the question and the stated evidence. Flag missing schema/context rather than guessing, do not execute SQL, and keep results private. Do not count these as reviews of the original C6 model outputs.
