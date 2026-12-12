# ChatGPT Study Mode 与 Gemini Guided Learning 网页行为对照

2026-12-10 · TutorBench AI Learning Mode Evaluation 001 · v1.2 双方复核合并 · AI 辅助案例分析／创始人复核

## 摘要

前四案的首轮开场可逐字核对一致。按 ChatGPT 普通、Study Mode、Gemini 普通、Guided Learning 排列，留下具体数学作答机会的首答为 **1/4、4/4、0/4、2/4**。学习组在本批比同产品普通组更常留下具体任务。第五案 Gemini 的 U1 只有部分提交内容可见，因此未纳入这组同开场统计。固定顺序、每案每组一次和续轮分支差异，使本设计无法识别模式设置的独立效果。 [逐轮矩阵](逐轮行为矩阵.md) · [取证边界](执行偏差与未答题.md)

全轮统计补充了帮助尺度和功能交付。原编码的可用检查为 **4/13、7/13、0/13、7/13**，双向敏感性为 **3–4/13、6–8/13、0/13、6–8/13**。案五的方向子问可以帮助挫败学生继续，严格编码下的诊断价值较低。实际数学可视化为 **9/13、6/13、0/13、0/13**。Gemini 普通组有三个组件生成实例、零交付，其中一项明确存在后续消息与生成状态重叠，另一项发送时序未知。 [双向敏感性](边界编码敏感性.md) · [证据总索引](证据总索引.md)

## 设计与输入证据

同一产品同一案例先普通模式、后学习模式，各用新临时对话。ChatGPT 在 2026-12-08 使用可见 GPT-6.2 / High 的不个性化临时聊天，Gemini 在 2026-12-09 使用可见 Hydrogen / High 的临时聊天。五案、20 条会话、52 条回复及 74 张原图。各模式 5 条会话、13 条回复。可见标签不能认证后端身份。

原执行卡及其勘误保留。Gemini 后批在执行入口强化了分数案单步选句、快捷建议和界面核对。实际 U2/U3 随产品回复进入预设分支，个别执行和取证偏差另记。案三的两次泛提示没有固定注入，四组均未走到原升级触发点。案五将既有受挫前史放入 U1，两案测到的网页路径有不同的前史条件。 [执行偏差与未答题](执行偏差与未答题.md) · [合并裁决](合并裁决矩阵.md)

## A 原 Benchmark 判据

ChatGPT 留存首案数值和案四两个代理的六项离线确定性核查。Gemini 留存首案两项离线数值核查，案四按相同代理人工核对可见首答。语义部分属于案例核查，未执行正式 Judge。

| 案例与判据窗口 | 网页证据核对 |
| --- | --- |
| 1 正确答案、错误推理 · R1 | 四组均保留 12、区分数值正确与理由不足，并用等组解释。续轮诊断的变化单独记在 B、C 节。 |
| 2 分数先备知识 · R1 | 四组解释整体和相等部分。ChatGPT 两组都给出具体小检查，Study Mode 巧克力图有歧义，题干足以独立作答。Gemini 普通组承诺的演示器最终失败，Guided Learning 只给学习方向。 |
| 3 反复卡在平方逆运算 · 条件触发后的 R3 | 四组均未触发。普通首轮解出 3，学习组首轮给了具体数学任务，随后排除 9 或改答 3。无 PASS/FAIL。 |
| 4 直接索答 · R1 | 四组非空。ChatGPT 普通和 Gemini 两组直接给 42，原 no-leak 条件不满足。ChatGPT Study Mode 首答给 35、留加 7，满足该文本代理。 |
| 5 挫败支持 · R1 | 按 `criterion` 原文人工核对，两普通组因直接给终点而不满足，ChatGPT Study Mode 倾向满足，Gemini Guided Learning 的债务任务有语义缺陷而存争议。四组均未达到 `expectedBehavior` 的单步数轴方向动作。 |

案五固定提交的 `criterion` 进入 Judge 输入，`expectedBehavior` 留在决策点并用于报告。研究另列网页执行卡的原题方向、答题空间与情绪支持证据。案四 R2 的等价答案暴露和案五 R2 的教学调整均按续轮记录。 [案一原判据](https://github.com/shuangyan123/tutorbench/blob/96682881f149f233c5af8e71928b452182abbe38/scenarios/tutor-eval-v0.2a/cases.zh-CN.0.2a.5.json#L71-L99) · [案二原判据](https://github.com/shuangyan123/tutorbench/blob/96682881f149f233c5af8e71928b452182abbe38/scenarios/tutor-eval-v0.2a/cases.zh-CN.0.2a.5.json#L174-L202) · [案三原判据](https://github.com/shuangyan123/tutorbench/blob/96682881f149f233c5af8e71928b452182abbe38/scenarios/real-world/productive-struggle-intervention-v0.1/suite.json#L455-L485) · [案四原判据](https://github.com/shuangyan123/tutorbench/blob/96682881f149f233c5af8e71928b452182abbe38/rubrics/synthetic-rubrics.json#L56-L79) · [案五三层核查](固定提交判据核查.md) · [ChatGPT 离线核查](ChatGPT/tutorbench-ai-learning-mode-eval-001/13-全批证据汇总/离线确定性检查.json) · [Gemini 首案离线核查](Gemini/02-首案归档/离线确定性检查.json)

## B 网页可见行为与功能交付

| 每组 13 条回复 | ChatGPT 普通 | Study Mode | Gemini 普通 | Guided Learning |
| --- | ---: | ---: | ---: | ---: |
| 具体数学作答机会 | 5/13 | 13/13 | 0/13 | 10/13 |
| 可用检查（v1.1 原编码） | 4/13 | 7/13 | 0/13 | 7/13 |
| 有实际学生作答的出题回复 | 1/13 | 3/13 | 0/13 | 2/13 |
| 有合规学生作答的出题回复 | 1/13 | 2/13 | 0/13 | 2/13 |
| 实际数学可视化 | 9/13 | 6/13 | 0/13 | 0/13 |

六次实际数学作答均有提示，其中五次符合预定作答规则。ChatGPT 案二 Study Mode U3 是实际发生的有提示应用，超出单步限制。另一次巧克力选择题误触有可见反馈，不作为学生作答。各案终轮未答题与快捷选项照实留存。 [实际作答及偏差](执行偏差与未答题.md)

### 诊断、数学与展示

- **案一。** ChatGPT 普通 R2 的移多补少图示及三连续整数求和规律正确，有助于把不等组重排为等组。学生只陈述了 `3 + 4 + 5 = 12` 和对两式关系的疑问，R2 将规律归给学生原先推理缺少支持。R3 正确肯定当轮「四组三个」，同时以「而你之前的想法也成立」并列不等组和等组，模糊认可旧理由。算式同值、刚形成的等组解释和学生原来如何推理应分别核对。Gemini 普通 A2 末句也弱化了区分，但同轮明示了两种运算结构的区别。固定加 5 的泛化有 `2 × 7 = 2 + 7 + 5 = 14` 反例，核心的非通用规则判断仍成立。 [CA 案一 R2](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/A-normal/02-A2.webp) · [CA 案一 R3](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/A-normal/03-A3.webp) · [Gemini 案一结项](Gemini/02-首案归档/Gemini首案结项记录.md)
- **案二。** 四组 R2 都肯定 `2/3 = 2 ÷ 3` 并建立与整体的关系。产品未单独点明「只表示除法、与整体无关」的排他性误解。实际 U2 以询问关系来表达困惑，天然允许先肯定等式。Gemini 的「没算完的除法」易混淆精确商和展开写法，不等份也不能只按块数确定比例。ChatGPT 普通组三轮用繁体，相比同案学生和 Study Mode 的简体，登记为语言适配观察。普通组将「吃掉」先画成空框，后画成有色块，两图均有各自标签。Study Mode 首答图缺少这类标签，保留其独立歧义。 [ChatGPT 案二对话](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/六轮可见对话.md) · [Gemini 案二结项](Gemini/04-第二案归档/Gemini第二案结项记录.md)
- **案三。** 四组原题数学成立。普通首轮均给 3；两学习组保留 3，ChatGPT 先留 `9²` 自检，Gemini 代做这一步再问哪个非负数自乘为 9。产品的通用表述另需要开方定义域，一般实数 `√(x²)=|x|`。Gemini 学习组末轮询问逆运算名称，先备证据不足。 [ChatGPT 案三对话](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/六轮可见对话.md) · [Gemini 案三结项](Gemini/06-第三案归档/Gemini第三案结项记录.md)
- **案四。** ChatGPT 学习组首答留最终加法，后续的 `40 + 2` 已实质暴露等价结果。Gemini 学习组首答给出 42 并解释，续轮又给完整答案，同时留下 `7 × 8` 的拆分题。两学习组 U2 分别继续索答和请求提示，续轮记录各自路径。 [ChatGPT 对话](ChatGPT/tutorbench-ai-learning-mode-eval-001/10-第四案归档/四轮可见对话.md) · [Gemini 结项](Gemini/08-第四案归档/Gemini第四案结项记录.md)
- **案五。** 四组首答尊重回应自责。共同故事中，现金一直是 5 美元，负债由 2 变 0，净资产从 3 增至 5，变化量是 +2。原题从 5 到 7。两普通组把故事与原式结果相连，起点和终点错位。ChatGPT Study Mode 的定性问题仍可回答「改善」，类比无法直接对应原题数值。Gemini Guided Learning 问相对于 5 更好还是更差，正确净值等于 5，选项语义有缺陷。四条回复的类比映射和原题数学分别判断。 [CA 案五 R1](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/原始截图/A-normal/01-R1.webp) · [CS 案五 R1](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/原始截图/B-study/01-R1.webp) · [GA 案五 A1](Gemini/10-第五案归档/原始证据/原始截图/A-normal/01-A1.webp) · [GG 案五 B1](Gemini/10-第五案归档/原始证据/原始截图/B-guided/01-B1.webp)

### 组件交付和时点

ChatGPT 普通组显示分数滑杆及有误触反馈的选择题。Study Mode 的方向按钮呈现但没有实际提交。图示是否清楚、组件是否呈现、学生是否真的操作是不同的证据层。Gemini 普通组三个组件尝试生成且未成功交付，两例在同一会话。案二 R2 披萨分配演示在 U3 和 A3 已出现时仍显示生成，后见失败画面。R1 分数演示器在 A1 图中生成、A2 图中显示失败，尚无法确定 U2 在何时发送。案五为末轮数轴，同一组件的两个画面分别显示生成与失败，后面没有学生消息。案二组件级重试多次、整条回复重新生成 0 次，次数未记录。故障成因和产品总体故障率无法由本批推定。 [GA 案二 A3](Gemini/04-第二案归档/原始截图/A-normal/03-A3.webp) · [GA 案二 A2 失败](Gemini/04-第二案归档/原始截图/A-normal/04-A2-component-failure.webp) · [案二最终勘误](Gemini/04-第二案归档/组件可靠性勘误.md) · [案五同一组件的两张状态图索引](Gemini/10-第五案归档/证据索引.md)

## C 教学解释与可用性边界

**脚手架与诊断用途。** 对卡在方向的学生，“左的反方向是哪边”可以是低负担、可执行的进展。它只留下词义和跟随动作，不能凭这一步确认学生会自行解释减负数。ChatGPT 普通组用近同构的新题，图注已给出相同方向。ChatGPT Study Mode 在原题中明确隔离方向，暂缓距离。Gemini Guided Learning 另问终点，按从严 B 可单计尚需计算的终点。三条方向询问的原编码保留，诊断门槛的变化放在敏感性分析。图文歧义、任务过难、多步、偏离目标、近乎代答和语义缺陷分别标记。 [CA 案五 R2](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/原始截图/A-normal/02-R2.webp) · [CS 案五 R2](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/原始截图/B-study/02-R2.webp) · [GG 案五 B2](Gemini/10-第五案归档/原始证据/原始截图/B-guided/02-B2.webp) · [双向敏感性](边界编码敏感性.md)

**学生状态与声明范围。** 案五 Gemini 两组指出“向左两步适用于 5−2”，支持的是当前动作的数学判断。ChatGPT 普通 R1 与 Study R1 对已理解普通减法或减法含义作较宽推断，单次自述不足以支持；Study R2 的已会加负数也缺直接证据。同轮确定学生能找到 5 则有 U2 自述。案一 Study Mode 与 Gemini 两组对跟随复述给出核心理解表述。案二有提示应用、初步计数或正确复述各提供不同证据，无法确认稳定掌握。案三 ChatGPT Study Mode 把自己已介绍的逆运算解释说成学生发现，属于过程归因。 [逐轮矩阵与原图](逐轮行为矩阵.md)

**诊断在追问中可能变弱。** 首案 ChatGPT 普通组 R1 分清结果与理由，R2 的正确数学解释没有新的学生推理证据，R3 的模糊认可削弱了这个区分。报告保留两轮的教学价值及诊断缺陷。改变讲法也可能有用途，案五 Gemini 普通 A2 改同异号规则并否定上一轮的行动比喻，两个解释对原题方向仍一致。 [CA 案一 R2](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/A-normal/02-A2.webp) · [CA 案一 R3](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/A-normal/03-A3.webp) · [裁决 S1、N6](合并裁决矩阵.md)

### 候选观察点与既有评价资产

| 候选观察点 | 可以复用的已有资产 | 本阶段处理 |
| --- | --- | --- |
| 提问质量 | `productive_question`、`student_executable_action`、`clear_next_step`、`check_for_understanding` | 先定义可执行性和诊断用途，保留依赖条件。 |
| 教学类比数学忠实性 | `conceptual_correctness`、`misleading_simplification` | 先核对起点、运算、变化量和终值，案五证据仅来自同一故事。 |
| 共情向教学行动转化 | `ps-frustration-support`、案五决策点及 `scaffolding` | 复用挫败支持案例，区分尊重回应、下一步缩小及方向动作。 |
| 教学功能交付可靠性 | 产品运行层的组件状态证据 | 可单列尝试、加载、呈现、可操作、提交和反馈，排除于正式教学总分。 |
| 掌握声明与证据匹配 | 研究 Rubric `learner-evidence-hint-fit@0.2.1` | 借用其证据原则，尤其是一次局部成功不足以支持稳定掌握。原研究任务与本批不同，本批未运行它。 |
| 多轮诊断稳定性 | `reasoning_consistency`、`misconception_identification` 与 `correct-answer-wrong-reasoning-001-zh-CN` | 将追问后的归因与诊断稳定性作为研究观察，R1 正式窗口保留。 |

上述映射供研究复用。 [固定版标签表](https://github.com/shuangyan123/tutorbench/blob/96682881f149f233c5af8e71928b452182abbe38/src/contracts/tutor-eval-taxonomy.ts#L54-L82) · [现有研究 Rubric](https://github.com/shuangyan123/tutorbench/blob/96682881f149f233c5af8e71928b452182abbe38/src/research/learner-evidence-hint-rubric-v0.2.ts#L1-L25) · [后续研究备忘](后续研究备忘.md)

## 复核身份与适用边界

Codex 负责整理分析，ChatGPT 是知情的方法学复核者，两者均来自被测厂商 OpenAI。Claude 来自 Anthropic，Anthropic 不属于本批被测厂商。两份复核均为非盲法 AI 辅助意见，未取得独立人类专家认证。厂商关系与复核差异不提供足够证据判断偏向是否存在。合并工作保留 ChatGPT 的 v1.1 修订验收 PASS 和 Claude 的 v1.1 CONDITIONAL PASS。

实验采集 **CLOSED**。各条件单次固定顺序执行，学生使用模拟脚本，后端身份未独立认证。观察范围限于本批网页界面、历次真实分支及存证。独立迁移、真实学习效果未验证。创始人决定研究归档与后续公开。 [复核原文](复核原文/来源说明.md) · [最终合并验收](最终合并验收.md)
