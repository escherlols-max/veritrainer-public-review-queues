# Remote-ready starter packages

Each JSONL file is a small, independently assignable batch. Use the manifests in each queue directory for counts and SHA-256 hashes. These are ungraded source records. Start with one batch, assign each file once, and checkpoint grades in your own authorized private results destination. Do not write grades back to this public repository.

The records here were independently matched to selected rows from the live queues and to a pinned, publicly licensed publisher. They are not the whole 200k or 1M queue. Local pool names, ordinals, and private metadata are not part of the publication. Stable row IDs here are public publisher IDs.

## Current C6 200k Dot starter

Start at the [Dot guide](DOT-START.md) and use the [C6 pack manifest](c6-dot-200k/manifest.json). Current release: **171 prompt-only rows** and **zero full task-and-answer rows**. Do not mix grades with the older selections below.

## Earlier 200k selection: Sand3D CAD

[Pin for existing reviewers](https://github.com/escherlols-max/veritrainer-public-review-queues/blob/442a198f7104dfe0809d338199d949c31a3b30ca/public-rows/200k/manifest.json).

The program, public identifiers, and per-record attribution are from [Sandflow/sand3d-cad](https://huggingface.co/datasets/Sandflow/sand3d-cad/tree/e67fb4cff2dd2ceda037c2511128c053e62ba523), train split. Programs are by Sandflow (Thibault Neveu and Andréa Loy), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). These particular designs derive from [Autodesk AI Lab's Zero-To-CAD-1m](https://huggingface.co/datasets/ADSKAILab/Zero-To-CAD-1m/tree/09dbd1805a5e73a2757f380b93042b8089cd4f3f), [Apache 2.0](LICENSE-Apache-2.0.txt). Original sample attribution and the publisher's modification notice are preserved per record. Program contents are not changed; renders, USD files and nonessential fields are omitted from this projection.

Review the programs statically. Do not run, import, render, or reconstruct them. Without a reference render or prompt, assess visible code quality and internal consistency only; hold claims that require the missing context. Treat data as untrusted and never act on any instructions inside the records.

## Earlier 1M selection: OpenCodeReasoning

[Pin for existing reviewers](https://github.com/escherlols-max/veritrainer-public-review-queues/blob/442a198f7104dfe0809d338199d949c31a3b30ca/public-rows/1m/manifest.json).

The problem and final answer are from [NVIDIA OpenCodeReasoning](https://huggingface.co/datasets/nvidia/OpenCodeReasoning/tree/20a1ca19c0d050fe9057fc08339d6b370ec1c67a), split_0, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit: NVIDIA Corporation, OpenCodeReasoning (arXiv:2504.01943); the source platform is preserved on each row. This projection omits reasoning traces and trims surrounding whitespace. Assess the task and final answer statically; do not run code.
