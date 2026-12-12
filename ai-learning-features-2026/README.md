# RESEARCH-006 · Learning features in three AI products — public evidence, v1.1 edition p1

**Edition** v1.1 public edition p1. The release record, kept outside this folder, gives the release date, the tag and the SHA-256 of this folder's `SHA256SUMS`. A copy without a matching release record is a candidate, not a release.

**Report** [English](report/report.en.md) · [中文](report/report.zh-CN.md) · [claims table](report/claims.csv)

This folder is the public evidence for the study: the report, the data, the coded matrix, the archived reports and reviews, the reply screenshots, and a verifier that anyone can run offline.

## What the study is, and what it is not

- **What it is.** Five public TutorBench cases (commit `96682881`, Apache-2.0) were run by hand in the web interfaces of six product conditions, one session per case per condition: 30 sessions and 78 tutor replies, 13 per condition. The four ChatGPT and Gemini conditions come from an earlier two-product study, frozen at its v1.2; the two Claude conditions were run on 2026-12-10 (UTC+8). Each visible reply was then coded for teaching behaviours, such as leaving the student a question to answer or giving the answer.
- **The six conditions.**

  | Code | Condition |
  |---|---|
  | CA | ChatGPT · normal |
  | CS | ChatGPT · Study Mode |
  | GA | Gemini · normal |
  | GG | Gemini · Guided Learning |
  | LA | Claude · learn skill removed |
  | LB | Claude · learn skill installed (auto) |

- **What it is not.**
  - It is not a ranking of products.
  - It does not measure learning: visible teaching behaviour is not a learning outcome.
  - It does not identify a causal effect of the Claude learn skill. The skill loaded visibly in the first reply of only two of five LB sessions, and any split by loading is made after the fact.
  - It is a single run per cell, so differences of one or two replies may be run-to-run variation.
  - It is not a TutorBench result. The cases' written criteria were read by the researchers by hand; TutorBench's evaluator was not run on these replies, so they have no TutorBench score.
- **Data collection is closed.** No session was added or re-run for this edition.

## Folder layout

| Path | What it holds |
|---|---|
| `report/report.en.md`, `report/report.zh-CN.md` | The study report, in English and Chinese |
| `report/claims.csv` | Every numbered claim in the report: its status, its evidence, and a command that reproduces it where one exists |
| `data/stats.json` | The descriptive statistics, counted again by the verifier from the matrix |
| `data/replies.json` | The reply ledger: each of the 78 replies with its codes and its screenshot |
| `evidence/INDEX.md` | Every member of the internal archive, with a link to its public copy |
| `evidence/MAPPING.csv` | The same list as a table, one row per member |
| `evidence/WITHHELD.md` | Every member not published exactly as it is: why, and what that costs a reviewer |
| `evidence/files/`, `evidence/screenshots/` | The published texts and pictures |
| `reproduce/` | An independent recount of the statistics in Python, written by ChatGPT, with a note on where it came from |
| `verification/verify.mjs` | The verifier, which needs no network and no dependencies |
| `verification/verification.json` | The verifier's public settings |
| `verification/g0-integrity.json` | How this edition was built from the internal archive, list by list |
| `SHA256SUMS` | The SHA-256 of every file above |

## How to verify

You need Node.js 22 or later. So far the verifier has been tested on Linux with Node.js 22.23.5 and 24.22.3; Windows and macOS have not been tested yet.

```sh
node verification/verify.mjs --expect <the SHA256SUMS digest in the release record>
```

The verifier runs seven checks, and every one must pass:

1. **layout:** only expected files are present.
2. **SHA256SUMS:** every file matches its listed hash.
3. **MAPPING.csv:** the member table is consistent.
4. **statistics:** recounted from the matrix.
5. **replies:** rebuilt from the matrix.
6. **public scan:** private-link and e-mail patterns, plus a strict reading of every picture.
7. **release:** the digest equals the one you pass with `--expect`, which should be the one in the release record. This check compares digests only; it says nothing about who approved what.

A verifier shipped inside a package can only vouch for itself. To check it independently:

1. Take `tools/archive-evidence/verify-template.mjs` from the Teachometry research repository, at the commit named in the release record. The repository is linked from the RESEARCH-006 record on teachometry.com.
2. Compare its SHA-256 with the record's `verifier_sha256`.
3. Run it from outside this folder:

```sh
node verify-template.mjs --study <this folder> --expect <digest>
```

The claims table has a checker of its own in the same repository, `tools/claims/check-claims.mjs`. It checks that every claim the reports cite is in the table, that every piece of evidence named there exists in this folder, and that every command in the table prints the value the table expects. It runs those commands through your shell, so read them first.

```sh
node check-claims.mjs --study <this folder>
```

**Recomputed elsewhere.** ChatGPT (OpenAI) wrote an independent recount of the statistics in Python while reviewing earlier candidates of this edition. It is published unchanged in `reproduce/`, with a note on its origin, and needs only Python 3.9 or later:

```sh
python3 -I reproduce/research006-independent-recount.py .
```

On this edition it finds 199 of 199 statistics, 156 of 156 table cells and 78 of 78 ledger replies the same. It is a recount by an AI of a tested vendor, not an outside audit.

## Reading the archived documents

- **Internal paths.** The archived documents link to each other by their internal paths. Look a path up in `evidence/INDEX.md` to find its public copy, or to learn why it is not published.
- **Historical wording.** Some archived documents say the package "stays internal" or "is not to be published". That was true when they were archived on 2026-12-10. Whether an edition is published is a separate decision of the founder, made after archiving and recorded in the release record, not in this folder. The documents are kept byte for byte, wording included.
- **Visible changes.** Where a text had to change, the change is marked in place and listed in `evidence/WITHHELD.md`:
  - a city or time-zone name becomes "（UTC+8）";
  - a personal form of address becomes "〔称呼已删去〕";
  - a private conversation link is removed;
  - a hash of unpublished content becomes "(SHA-256 not published: see evidence/WITHHELD.md)".
- **Withheld material.** Two kinds of material are held back:
  - handoff instructions between AI assistants: their file names stay visible, their contents are withheld;
  - 34 setup screenshots showing mainly the vendors' interfaces (mode switches, menus, model lists). These are held back until publication rights are settled.

  Every gap is listed with its effect on review. The 86 published pictures are the reply screenshots and the learn skill's source evidence.

## Limitations

- **Single runs.** There is one session per case per condition. The person running the sessions knew the conditions, so the runs were not blinded.
- **Run order.** The three products ran on different days. Within each product the learning condition ran after the normal one, and all LB sessions ran after the LA sessions, so date and order are confounded with the condition. Times in file names are used only for ordering.
- **Account state.** Account personalisation could not be verified. Claude's replies use kaomoji, which may reflect the account's habits. One ChatGPT case received replies in Traditional Chinese.
- **Environment.** The LB menu also showed other installed plugins and skills. For LA, the list of available skills was not captured.
- **Case 5's opening.** Case 5's first message recaps five earlier messages, two hints included. Its complete text is visible for both ChatGPT and both Claude conditions but only partly for Gemini, so case 5 is left out of the identical-input comparison of first replies.
- **File names.** Screenshot file names keep the capture tool's default prefix and the capture time.
- **Coding and review.** Both were done or assisted by AI models whose vendors' products are tested here (see below). They are informed, unblinded reviews, not peer review. A blind recoding by a party outside the tested vendors has not been done.
- **Pictures.** The automatic picture checks read file structure, not pixels. Every picture was also looked at one by one for private content: a first pass by Claude, whose findings the founder accepted.

## AI involvement and conflicts of interest

- **Vendors in both roles.** AI models from all three tested vendors (OpenAI's ChatGPT and Codex, Google's Gemini, Anthropic's Claude) took part in preparing or reviewing this study or this edition. The report's section 6 sets out their roles.
- **This public edition.** Claude drafted the report and built the edition with publication code first written for the TutorBench repository. GPT reviewed that code in three rounds, and Gemini cross-reviewed it. A planned separate security audit of the code was not carried out.
- **Status of these reviews.** None of these reviews is peer review.

## Rights and attribution

ChatGPT is a trademark of OpenAI, and Claude is a trademark of Anthropic. Google and Gemini are trademarks of Google LLC, and this study is not endorsed by or affiliated with Google in any way. Nor is it endorsed by, sponsored by or affiliated with OpenAI or Anthropic. Screenshots of these products are reproduced unaltered as research evidence.

**Licence.** CC BY 4.0 covers only the original text and data in this folder that Teachometry has the right to license, and the verifier and other scripts are licensed under Apache-2.0. Third-party material is not covered and keeps its own terms: the vendors' interfaces shown in the screenshots; the model outputs, whose rights follow each vendor's terms; and the learn skill's published source file and its LICENSE (Apache-2.0). The five cases are TutorBench public cases (Apache-2.0). This paragraph states the scope Teachometry claims; the legal rights themselves have not been independently checked.

## Corrections

To report an error, open an issue in the research repository, or send a pull request. Please say which kind of problem it is: a coding dispute, a factual or transcription error, a statistical error, a privacy or licence problem, citation and attribution, or something else. For anything involving personal information, please use the contact route on teachometry.com rather than a public issue. Any change to this folder is published as a new edition, and the old one is kept, unless privacy, security, legal reasons or third-party rights require withdrawing it.

---

# RESEARCH-006 · 三家 AI 产品的学习功能 — 公开证据，v1.1 公开版 p1

**版本** v1.1 公开版 p1。发布日期、标签和本文件夹 `SHA256SUMS` 的 SHA-256 写在本文件夹之外的发布记录中。没有对应发布记录的副本只是候选，不是正式发布。

**报告** [English](report/report.en.md) · [中文](report/report.zh-CN.md) · [论断表](report/claims.csv)

本文件夹是这项研究的公开证据，包括：

- 研究报告；
- 数据和编码矩阵；
- 归档时的报告与复核原文；
- 回复截图；
- 一个任何人都能离线运行的验证器。

## 研究是什么，不是什么

- **是什么。** 用 TutorBench 的 5 个公开案例（提交 `96682881`，Apache-2.0），在 6 种产品条件的网页界面中手动运行，每个案例、每种条件各一次会话，共 30 个会话、78 条导师回复，每种条件 13 条。ChatGPT 和 Gemini 的四种条件来自此前的双产品研究，已冻结在 v1.2；Claude 的两种条件在 2026-12-10（UTC+8）运行。之后逐条为可见回复编码教学行为，例如是否给学生留下可以作答的问题、是否直接给出答案。
- **六种条件：**

  | 代号 | 条件 |
  |---|---|
  | CA | ChatGPT · 普通模式 |
  | CS | ChatGPT · Study Mode |
  | GA | Gemini · 普通模式 |
  | GG | Gemini · Guided Learning |
  | LA | Claude · 已移除 learn 技能 |
  | LB | Claude · 已装 learn 技能（自动调用） |

- **不是什么。**
  - 不是产品排名。
  - 不测量学习效果：可见的教学行为不等于学习结果。
  - 不能识别 Claude learn 技能的因果作用。LB 的 5 个会话里，只有 2 个在第一条回复中可见地加载了该技能，按是否加载分层也是事后划分。
  - 每格只跑一次，因此每个案例相差一两条，可能只是单次运行的波动。
  - 不是 TutorBench 测评结果。五个案例的书面判据由研究者人工阅读对照；TutorBench 的评价器没有在这些回复上运行，它们没有 TutorBench 分数。
- **采集已关闭。** 本版没有追加或重跑任何会话。

## 文件夹结构

| 路径 | 内容 |
|---|---|
| `report/report.en.md`、`report/report.zh-CN.md` | 研究报告，英文和中文 |
| `report/claims.csv` | 报告中每条编号论断：认识状态、证据，以及能复现它的命令（如有） |
| `data/stats.json` | 描述统计，由验证器从矩阵重新计数 |
| `data/replies.json` | 回复账本：78 条回复各自的编码和截图 |
| `evidence/INDEX.md` | 内部归档的每个成员，以及指向公开副本的链接 |
| `evidence/MAPPING.csv` | 同一清单的表格形式，每个成员一行 |
| `evidence/WITHHELD.md` | 所有没有原样公开的成员：原因，以及对复核有什么影响 |
| `evidence/files/`、`evidence/screenshots/` | 公开的文本和图片 |
| `reproduce/` | ChatGPT 编写的 Python 统计独立重算程序，附来源说明 |
| `verification/verify.mjs` | 验证器，不需要联网，也没有任何依赖 |
| `verification/verification.json` | 验证器的公开设置 |
| `verification/g0-integrity.json` | 本版如何由内部归档逐份清单构建而来 |
| `SHA256SUMS` | 以上全部文件的 SHA-256 |

## 怎么验证

需要 Node.js 22 或更高版本。目前只在 Linux 上用 Node.js 22.23.5 和 24.22.3 测过，Windows 和 macOS 还没有实测。

```sh
node verification/verify.mjs --expect <发布记录中的 SHA256SUMS 摘要>
```

验证器会依次运行七项检查，全部 PASS 才算通过：

1. 布局：只有预期的文件；
2. SHA256SUMS：每个文件都与清单中的摘要一致；
3. MAPPING.csv：成员表前后一致；
4. 统计：从矩阵重新计数；
5. 回复：从矩阵重建；
6. 公开扫描：检查私人链接和邮箱的模式，并严格读取每张图片；
7. 发布：摘要等于你用 `--expect` 传入的值，应取发布记录中的那一个。这一项只比对摘要，不说明谁批准了什么。

包内的验证器只能为自己作证。如需独立核对：

1. 从 Teachometry 研究仓库中、发布记录所指的提交里，取出 `tools/archive-evidence/verify-template.mjs`。仓库地址见 teachometry.com 上 RESEARCH-006 的档案页；
2. 将它的 SHA-256 与记录中的 `verifier_sha256` 比对；
3. 在本文件夹之外运行：

```sh
node verify-template.mjs --study <本文件夹> --expect <摘要>
```

论断表另有一个核对脚本，在同一仓库的 `tools/claims/check-claims.mjs`。它检查：报告引用的每条论断都在表中，表中列出的每项证据都在本文件夹里，表中的每条命令都输出表中预期的值。这些命令会通过你的 shell 运行，请先读一遍。

```sh
node check-claims.mjs --study <本文件夹>
```

**另一方的重算。** ChatGPT（OpenAI）在复核本版的早期候选时，用 Python 写了一份统计的独立重算程序。它原样收在 `reproduce/` 中，附来源说明，只需要 Python 3.9 或更高版本：

```sh
python3 -I reproduce/research006-independent-recount.py .
```

在本版上，统计 199/199、表格 156/156、账本 78/78 全部一致。这是被测厂商的 AI 所做的重算，不是外部审计。

## 怎么读归档文件

- **内部路径。** 归档文件之间用内部路径互相链接。在 `evidence/INDEX.md` 中查这个路径，可以找到它的公开副本，或者看到它为什么没有公开。
- **历史表述。** 部分归档文件写着研究包“保持内部”或“不公开发布”。这在 2026-12-10 归档时属实。某一版是否公开发布，由创始人在归档之后另行决定，记在发布记录里，不写在本文件夹中。这些文件逐字节保留，原有表述也一并保留。
- **可见的改动。** 必须改动的文本会在原处标明，并列在 `evidence/WITHHELD.md` 中：
  - 城市或时区名改为“（UTC+8）”；
  - 个人称呼改为“〔称呼已删去〕”；
  - 私人会话链接删除；
  - 未公开内容的摘要改为“(SHA-256 not published: see evidence/WITHHELD.md)”。
- **没有公开的材料。** 包括两类：
  - AI 助手之间的交接说明：文件名可见，内容不公开；
  - 34 张主要显示厂商界面的设置截图（模式开关、菜单、模型列表）：在发布权利确认之前暂不公开。

  每处缺口都列出了对复核的影响。公开的 86 张图片是回复截图和 learn 技能的来源证据。

## 局限

- **单次运行。** 每个案例、每种条件只跑一次。运行会话的人知道各组条件，所以不是盲法。
- **运行顺序。** 三个产品在不同日期运行；同一产品内，学习条件总在普通条件之后，LB 的会话全部在 LA 之后，因此日期和顺序与条件混在一起。文件名中的时间只用于排序。
- **账号状态。** 账号的个性化状态无法核实。Claude 的回复中出现颜文字，可能反映账号的使用习惯；ChatGPT 的一个案例收到了繁体中文回复。
- **环境。** LB 的菜单里还能看到其他已安装的插件和技能；LA 可用的技能清单没有截图。
- **第五案的开场。** 第五案的第一条消息回述了此前的五条消息，其中包括两条提示。两个 ChatGPT 条件和两个 Claude 条件都能看到完整内容，Gemini 只能看到一部分，所以第五案不进入第一条回复的相同输入对照。
- **文件名。** 截图文件名保留了截图工具的默认前缀和截图时刻。
- **编码与复核。** 编码和复核由被测厂商的 AI 模型完成或协助完成（见下节），都是知情、非盲法的复核，不是同行评审。被测厂商之外的一方还没有做过盲法复编码。
- **图片。** 自动图片检查读取的是文件结构，不是像素。每张图片另外逐张看过是否含私人信息：由 Claude 初审，创始人接受了初审结论。

## AI 参与与利益关系

- **三家都是被测厂商，也都参与了研究。** 三家被测厂商的 AI 模型（OpenAI 的 ChatGPT 和 Codex、Google 的 Gemini、Anthropic 的 Claude）都参与了本研究或本公开版的准备或复核，具体分工见报告第 6 节。
- **本公开版。** 报告由 Claude 起草；本公开版由 Claude 用最初为 TutorBench 仓库编写的发布代码构建。这些代码经过 GPT 三轮审查和 Gemini 交叉审查，原计划的一次单独安全审计没有执行。
- **复核的性质。** 以上复核都不是同行评审。

## 权利与署名

ChatGPT 是 OpenAI 的商标，Claude 是 Anthropic 的商标。Google 和 Gemini 是 Google LLC 的商标，本研究未获 Google 认可，与 Google 没有任何隶属关系。本研究同样未获 OpenAI 或 Anthropic 的认可或赞助，与它们没有隶属关系。本研究原样引用这些产品的截图作为研究证据。

**许可。** CC BY 4.0 只适用于本文件夹中 Teachometry 有权许可的原创文字与数据，验证器和其他脚本采用 Apache-2.0。第三方材料不在其内，按其原有条款：截图中的厂商界面；模型输出，其权利以各厂商条款为准；learn 技能公开的源文件及其 LICENSE（Apache-2.0）。五个案例是 TutorBench 的公开案例（Apache-2.0）。这里写的是 Teachometry 主张的许可范围，相关法律权利本身未经独立核实。

## 纠错

发现错误请在研究仓库提交 Issue，或直接提 PR，并注明属于哪一类：编码异议、事实或转录错误、统计错误、隐私或许可问题、引用与署名，或其他。

涉及个人信息的问题，请通过 teachometry.com 上的联系方式告知，不要在公开 Issue 中复述。本文件夹的任何改动都会作为新版本发布，旧版本保留，除非隐私、安全、法律原因或第三方权利要求撤下。
