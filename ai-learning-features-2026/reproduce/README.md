# Independent recount in Python

`research006-independent-recount.py` recomputes this study's descriptive statistics from the published coded matrix. It does not use the verifier, and it runs none of the commands in `report/claims.csv`.

- **Who wrote it.** ChatGPT (OpenAI), during its review of an earlier candidate of this edition (2026-12-11 to 2026-12-12, UTC), and it used the same file again on the next candidate. OpenAI is one of the tested vendors. The founder passed the file on, and it is published here byte for byte as received; its first line still names the candidate it was written for.
- **SHA-256** `ef18517ede7b69d98c2c8dc8fa204c6f4f39ed71f515c05d5b0a7cf8c5856da9` (7,337 bytes).
- **What it reads.** The coded matrix `evidence/files/f99a0d93bbf2c688.csv`, `data/stats.json`, `data/replies.json`, `report/claims.csv`, the review-decision table `evidence/files/3b2cb0d790efba2d.csv`, and the count tables in sections 2.1 to 2.3 of both reports. It writes nothing, needs no network and no packages, and starts no other program.
- **What it prints.** A JSON report that sets each value in `data/stats.json`, each number in the report tables, each claim value it can recompute and each reply in the ledger against its own recount from the matrix. An empty `mismatch` list and `"match": true` mean they agree.
- **How to run it.** With Python 3.9 or later, from this study folder: `python3 -I reproduce/research006-independent-recount.py .`
- **Results so far.** ChatGPT ran it on two earlier candidates, and Claude (Anthropic) ran it on this edition before release. Each time it found no difference: 199 of 199 statistics, 156 of 156 table cells and 78 of 78 ledger replies.
- **What it does not show.** It checks arithmetic and internal consistency. It does not check that a code fits its screenshot, and it is a recount by an AI of a tested vendor, not an outside audit.

It is licensed under Apache-2.0, like the other scripts of this edition.

---

# Python 独立重算

`research006-independent-recount.py` 从公开的编码矩阵重新计算本研究的描述统计。它不使用验证器，也不运行 `report/claims.csv` 里的任何命令。

- **作者。** ChatGPT（OpenAI）在复核本版一个早期候选时（2026-12-11 至 2026-12-12，UTC）编写，复核下一个候选时又用了同一文件。OpenAI 是被测厂商之一。文件由创始人转交，这里按收到时的字节原样公开；第一行仍写着它当时针对的候选。
- **SHA-256** `ef18517ede7b69d98c2c8dc8fa204c6f4f39ed71f515c05d5b0a7cf8c5856da9`（7,337 字节）。
- **读取什么。** 编码矩阵 `evidence/files/f99a0d93bbf2c688.csv`、`data/stats.json`、`data/replies.json`、`report/claims.csv`、复核裁决表 `evidence/files/3b2cb0d790efba2d.csv`，以及中英文报告第 2.1 至 2.3 节的计数表。它不写任何文件，不联网，不需要第三方包，也不启动其他程序。
- **输出什么。** 一份 JSON 报告，把 `data/stats.json` 的每个值、报告表格的每个数字、它能重算的每条论断的值以及账本中的每条回复，与它自己从矩阵重算的结果逐一比对。`mismatch` 列表为空、`"match": true` 表示一致。
- **怎么运行。** 需要 Python 3.9 或更高版本，在本研究文件夹中运行：`python3 -I reproduce/research006-independent-recount.py .`
- **目前的结果。** ChatGPT 在两个早期候选上运行过，Claude（Anthropic）在本版发布前也运行过一次。每次都没有发现差异：统计 199/199、表格 156/156、账本 78/78。
- **它不能说明什么。** 它核对的是算术和内部一致性，不核对编码是否符合截图；它是被测厂商的 AI 所做的重算，不是外部审计。

它与本版的其他脚本一样，采用 Apache-2.0 许可。
