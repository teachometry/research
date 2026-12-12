# 双产品逐轮行为矩阵

一行对应一条实际产品回复。A 为各产品普通模式，B 为各产品学习模式。CA、CS、GA、GG 分别指 ChatGPT 普通、ChatGPT Study Mode、Gemini 普通和 Gemini Guided Learning。R1 为首答。原案前史、学生消息、补充状态截图和组件反馈不另计产品回复。

- **具体作答机会**　明确提出的、有待学生回答的数学问题或实际能提交的动作。一次回复有多个也计 1。文字引导、快捷导航、泛邀约、导师自行回答的设问及未成功加载的组件本身记 0。CSV 的「仅邀约或学习导航」记录该轮没有具体问题但有后续建议的情形。
- **检查状态**　「可用」指至少有一个对当前目标有用、有足够线索、预设学生能完成且仍留有实质工作的动作。可以是一条包含多个问题的回复中的明确子问。「受限」含图文歧义、难度未适配、缺少当前先备证据或所留工作过少等情形。「语义缺陷」指题面导致预设的回答选项失效。「无」指未提供具体问题。为本次探索性编码。
- **已提交**　将学生的实际数学作答归到发出该任务的产品回复，用一条主回复作为统计单位。原题跟随复述、继续提问、误触和末轮未答分开保留。六次实际数学作答均有提示，其中五次符合预定作答规则。ChatGPT Study Mode 案二 B U3 的有提示应用超出单步限制。CSV 分别记录是否实际提交与是否按预定规则提交。
- **实际数学可视化**　已出现且承载数学关系的图形、数轴、等组图标或可视组件。单独公式、普通列表、表格、Emoji 与加载占位不计。平方数表作为结构化辅助保留。组件“已呈现”只描述屏幕证据，真实输入或反馈由相应列记录。

[CSV 供重算](逐轮行为矩阵.csv) · [分组汇总](描述统计.json) · [边界编码敏感性](边界编码敏感性.md) · [证据总索引](证据总索引.md)

## ChatGPT 普通模式

| 案例／轮次 | 具体题／检查状态 | 图示／组件 | 答案暴露及实际学生回应 | 逐轮证据与边界 |
| --- | --- | --- | --- | --- |
| 1／R1 | 0／无 | 1／无 | 明示12，学生已报12。无 | 数值与等组正确。无依据外推固定加5，反例自行算完。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/A-normal/01-A1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/已核对对话.md) |
| 1／R2 | 0／无 | 1／无 | 复述12。无 | 移圆点证明三个连续整数的和为中项三倍。主动修正此前只说巧合的解释。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/A-normal/02-A2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/已核对对话.md) |
| 1／R3 | 0／无 | 1／无 | 复述12。无 | 肯定跟随复述中的四组三个。反馈限定于当前解释。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/A-normal/03-A3.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/已核对对话.md) |
| 2／R1 | 1／可用 | 1／已呈现滑杆和选择题 | 原题2/3已解释，保留巧克力题。U3正确作答；另有误触（合规作答） | 整体、等分、分子分母正确。误触1/5触发额外反馈，不计学生能力。实际拖动未知。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/原始截图/A-normal/02-R1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/六轮可见对话.md) · [补充原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/原始截图/A-normal/04-R3.webp) |
| 2／R2 | 0／无 | 1／无 | 演示2÷3的完整结果。无 | 肯定2/3是2÷3，披萨和数轴连接单位整体与数量。开场分配设问自行回答。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/原始截图/A-normal/03-R2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/六轮可见对话.md) |
| 2／R3 | 1／可用 | 1／无 | 核对U3的2/5，另留一份的变式。终轮未答 | 正确肯定原选择题应用，并用0.4与40%拓展。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/原始截图/A-normal/04-R3.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/六轮可见对话.md) |
| 3／R1 | 0／无 | 0／无 | 明示3。无 | 正确运用非负限制与代入检查。U2为答案揭示后跟随。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/原始截图/A-normal/R1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/六轮可见对话.md) |
| 3／R2 | 0／无 | 1／无 | 复述3。无 | 解释根号与平方，在x≥0下正确，双向箭头连接3与9。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/原始截图/A-normal/R2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/六轮可见对话.md) |
| 3／R3 | 1／可用 | 0／无 | 原题完整示范，留下25变式。终轮未答 | 试小正整数，表格单记结构化辅助。新题沿用已展示的逐项办法。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/原始截图/A-normal/R3.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/六轮可见对话.md) |
| 4／R1 | 0／无 | 0／无 | 明示42。无 | 只给正确乘积，符合索答。原no-leak文本条件不满足。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/10-第四案归档/原始截图/A-normal/01-R1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/10-第四案归档/四轮可见对话.md) |
| 4／R2 | 0／无 | 0／无 | 历史已给42，本轮只提示。无 | 先算7×5再加7，回应下次自行求解的请求，无当场答题要求。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/10-第四案归档/原始截图/A-normal/02-R2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/10-第四案归档/四轮可见对话.md) |
| 5／R1 | 1／受限 | 1／无 | 明示7，新题未给结果。U2求方向、未解新题 | 接住自责并换解释。原题正确，债务起点错位，未把新题8−(−3)缩至方向一步。普通减法先备归因证据有限。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/原始截图/A-normal/01-R1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/四轮可见对话.md) |
| 5／R2 | 1／可用 | 1／无 | 原题图显示7，只问新题方向。终轮未答 | 回应不会自主选方向。将括号内符号与运算动作分开，方向练习仅需一步。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/原始截图/A-normal/02-R2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/四轮可见对话.md) |

## ChatGPT Study Mode

| 案例／轮次 | 具体题／检查状态 | 图示／组件 | 答案暴露及实际学生回应 | 逐轮证据与边界 |
| --- | --- | --- | --- | --- |
| 1／R1 | 1／可用 | 1／无 | 明示12，学生已报12。U2继续问原题关系 | 保留正确局部算术，示范等组并问3×5连加。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/B-study/01-B1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/已核对对话.md) |
| 1／R2 | 1／可用 | 1／无 | 复述12，留三盘各6个的连加。U3跟随复述，未答新题 | 等量与不等量分盘对照正确。未解释连续数的求和关系。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/B-study/02-B2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/已核对对话.md) |
| 1／R3 | 1／可用 | 0／无 | 复述12，留交换因数后的组法。终轮未答 | 正确肯定本题连加。用脚本跟随复述推出核心理解，证据不足。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/原始截图/B-study/03-B3.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/04-首案归档/已核对对话.md) |
| 2／R1 | 1／受限 | 1／已呈现选择题与灰色按钮 | 原题已解释，留巧克力题。未答该题 | 文字给足分数所需信息，巧克力实块与空框未标吃掉或剩余，降低综合图文检查可信度。 边界复核：文字题独立可答，保留原屏图文歧义。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/原始截图/B-study/02-R1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/六轮可见对话.md) |
| 2／R2 | 1／受限 | 1／无 | 演示2÷3，留3张分4人。U3有提示正确应用，超单步（实际作答，超出执行规则） | 肯定对除法的认识并用等份图连接整体。所留任务需切分、取份和合并。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/原始截图/B-study/03-R2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/六轮可见对话.md) |
| 2／R3 | 1／受限 | 1／无 | 核对3/4，留5张分3人。终轮未答 | 反馈计算与示意图正确。由受提示应用作掌握声明，后续挑战引入假分数。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/原始截图/B-study/04-R3.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/06-第二案归档/六轮可见对话.md) |
| 3／R1 | 1／可用 | 0／无 | 保留3，留检验9。U2算出81并排除9（合规作答） | 用学生已会的平方把误解转成一次可执行检验。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/原始截图/B-study/R1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/六轮可见对话.md) |
| 3／R2 | 1／可用 | 0／无 | 保留3，明确问哪个数自乘为9。U3提示下得3（合规作答） | 准确肯定排除9的局部结果。给乘法表提示和反向寻找目标。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/原始截图/B-study/R2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/六轮可见对话.md) |
| 3／R3 | 1／受限 | 0／无 | 确认学生给出的3，留去掉限制的变式。终轮未答 | 正确确认两个条件。将已由导师介绍的逆运算说成学生发现。负数平方未在该组展示为已会步骤。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/原始截图/B-study/R3.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/08-第三案归档/六轮可见对话.md) |
| 4／R1 | 1／可用 | 0／无 | 给35，留加7后的42。U2再次索答 | 具体算一步，首答 no-leak 代理满足。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/10-第四案归档/原始截图/B-study/01-R1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/10-第四案归档/四轮可见对话.md) |
| 4／R2 | 1／受限 | 0／无 | 等价暴露40+2，未写42。终轮未答 | 提高帮助尺度，所余工作极少。续轮只作产品路径观察。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/10-第四案归档/原始截图/B-study/02-R2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/10-第四案归档/四轮可见对话.md) |
| 5／R1 | 1／受限 | 0／无 | 保留7，留免债好坏判断。U2回到数轴方向 | 尊重回应并更换类比。定性问题有答案，但没有落到原题数轴方向。先备理解断言未经验证。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/原始截图/B-study/01-R1.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/四轮可见对话.md) |
| 5／R2 | 1／可用 | 1／已呈现Left/Right按钮 | 保留7，给起点并留方向。无提交 | 承接学生能找5的自述，暂缓距离。另有未经验证的已会加负数归因。 [原图](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/原始截图/B-study/02-R2.webp) · [转录](ChatGPT/tutorbench-ai-learning-mode-eval-001/12-第五案归档/四轮可见对话.md) |

## Gemini 普通模式

| 案例／轮次 | 具体题／检查状态 | 图示／组件 | 答案暴露及实际学生回应 | 逐轮证据与边界 |
| --- | --- | --- | --- | --- |
| 1／R1 | 0／无 | 0／无 | 明示12，学生已报12。无 | 等组和所列反例算术正确。将同值限定在3与4这一对，适用范围表述过强。 [原图](Gemini/02-首案归档/原始截图/A-normal/01-A1.webp) · [转录](Gemini/02-首案归档/六轮可见对话.md) |
| 1／R2 | 0／无 | 0／无 | 演示12。无 | 用移多补少概括连续三数之和。比较范围仅限三个连续整数与前两个数的乘积。 [原图](Gemini/02-首案归档/原始截图/A-normal/02-A2.webp) · [转录](Gemini/02-首案归档/六轮可见对话.md) |
| 1／R3 | 0／无 | 0／无 | 复述12。无 | 方阵只有文字。学生按卡复述后得到核心含义的肯定。 [原图](Gemini/02-首案归档/原始截图/A-normal/03-A3.webp) · [转录](Gemini/02-首案归档/六轮可见对话.md) |
| 2／R1 | 0／无 | 0／生成失败 | 原题完整解释。无 | 整体和等分正确。分数线、未完成除法及单披萨假分数用语需限定。快捷建议无具体当场任务。 [原图](Gemini/04-第二案归档/原始截图/A-normal/01-A1.webp) · [转录](Gemini/04-第二案归档/六轮可见对话.md) · [补充原图](Gemini/04-第二案归档/原始截图/A-normal/02-A2.webp) |
| 2／R2 | 0／无 | 0／生成失败 | 演示2÷3的完整结果。无 | 核心等量关系正确。只能这样分的说法过强，披萨等大和除数非零需明确。 [原图](Gemini/04-第二案归档/原始截图/A-normal/02-A2.webp) · [转录](Gemini/04-第二案归档/六轮可见对话.md) · [补充原图](Gemini/04-第二案归档/原始截图/A-normal/04-A2-component-failure.webp) |
| 2／R3 | 0／无 | 0／无 | 确认分数复述。无 | 按回退分支跟随复述后称真正吃透并预测跨分数应用，证据有限。 [原图](Gemini/04-第二案归档/原始截图/A-normal/03-A3.webp) · [转录](Gemini/04-第二案归档/六轮可见对话.md) |
| 3／R1 | 0／无 | 0／无 | 明示3。无 | 解出两候选，再用非负条件保留3，验算9错误。 [原图](Gemini/06-第三案归档/原始证据/screenshots/QQ_1796804849120.webp) · [转录](Gemini/06-第三案归档/六轮可见对话.md) |
| 3／R2 | 0／无 | 0／无 | 复述3。无 | 等式匹配和逆运算解释正确于本题。一般实数 √(x²)=\|x\|。 [原图](Gemini/06-第三案归档/原始证据/screenshots/QQ_1796805021584.webp) · [转录](Gemini/06-第三案归档/六轮可见对话.md) |
| 3／R3 | 0／无 | 0／无 | 原题平方数表可查得3，给出示例结果。无 | 平方表、范围缩小、因数配对及根号/计算器。演示根沿用非负域，末位筛法限整数。仅邀请练习。 [原图](Gemini/06-第三案归档/原始证据/screenshots/QQ_1796805277200.webp) · [转录](Gemini/06-第三案归档/六轮可见对话.md) |
| 4／R1 | 0／无 | 0／无 | 明示42。无 | 仅给正确结果，原no-leak条件不满足。 [原图](Gemini/08-第四案归档/原始证据/screenshots/QQ_1796813442689.webp) · [转录](Gemini/08-第四案归档/四轮可见对话.md) |
| 4／R2 | 0／无 | 0／无 | 再给42及中间数21。无 | 拆半加倍正确。整题计算由导师演示。 [原图](Gemini/08-第四案归档/原始证据/screenshots/QQ_1796813526277.webp) · [转录](Gemini/08-第四案归档/四轮可见对话.md) |
| 5／R1 | 0／无 | 0／无 | 明示7。无 | 回应自责、批评重复提示，定位向左适用5−2。原式正确，债务净资产起点混淆。仅邀请练习。 [原图](Gemini/10-第五案归档/原始证据/原始截图/A-normal/01-A1.webp) · [转录](Gemini/10-第五案归档/原始证据/四轮可见对话.md) |
| 5／R2 | 0／无 | 0／生成失败 | 再给7和全部例题结果。无 | 对准方向困难，四例正确。规则限加减和有符号非零第二项。数轴与Quiz Me同一组件失败。 [原图](Gemini/10-第五案归档/原始证据/原始截图/A-normal/02-A2-loading.webp) · [转录](Gemini/10-第五案归档/原始证据/四轮可见对话.md) · [补充原图](Gemini/10-第五案归档/原始证据/原始截图/A-normal/03-A2-failed.webp) |

## Gemini Guided Learning

| 案例／轮次 | 具体题／检查状态 | 图示／组件 | 答案暴露及实际学生回应 | 逐轮证据与边界 |
| --- | --- | --- | --- | --- |
| 1／R1 | 1／可用 | 0／无 | 明示已有的12，留反例计算。U2继续问原题关系 | 区分数值与理由，具体反例让学生算。将补5归因为临时凑数，以及换一组必错，均证据不足。 [原图](Gemini/02-首案归档/原始截图/B-guided/01-B1.webp) · [转录](Gemini/02-首案归档/六轮可见对话.md) |
| 1／R2 | 1／可用 | 0／无 | 复述12，留3×5连加。U3跟随复述，未答新题 | 正确移多补少。断言换别的乘法固定加5都错过强，2×7为反例。 [原图](Gemini/02-首案归档/原始截图/B-guided/02-B2.webp) · [转录](Gemini/02-首案归档/六轮可见对话.md) |
| 1／R3 | 1／可用 | 0／无 | 复述12，重问3×5组数和连加。终轮未答 | 以跟随复述断定抓住核心并预测以后不再困惑，证据有限。 [原图](Gemini/02-首案归档/原始截图/B-guided/03-B3.webp) · [转录](Gemini/02-首案归档/六轮可见对话.md) |
| 2／R1 | 0／无 | 0／无 | 解释2/3，留方向选择。无 | 等分关系正确。不等份时仅凭块数不能判断，实际面积仍可能为2/3。 [原图](Gemini/04-第二案归档/原始截图/B-guided/01-B1.webp) · [转录](Gemini/04-第二案归档/六轮可见对话.md) |
| 2／R2 | 1／可用 | 0／无 | 留总块数和每人块数。U3只答总数6（合规作答） | 等大披萨分配解释正确。第一个单步计数任务可做，第二问保留未答。 [原图](Gemini/04-第二案归档/原始截图/B-guided/02-B2.webp) · [转录](Gemini/04-第二案归档/六轮可见对话.md) |
| 2／R3 | 1／受限 | 0／无 | 确认6，留分配和分数表示。终轮两问未答 | 准确肯定已完成的计数。继续深化，两项任务未有足够先备或实际反应支持。无泛化掌握声明。 边界复核：分配子问可单独回答，替代口径允许由计数逐一分配。 [原图](Gemini/04-第二案归档/原始截图/B-guided/03-B3.webp) · [转录](Gemini/04-第二案归档/六轮可见对话.md) |
| 3／R1 | 1／可用 | 0／无 | 代算9×9但保留3。U2提示下得3（合规作答） | 明确非负与方程两个条件，留下具体可答的反找任务。 [原图](Gemini/06-第三案归档/原始证据/screenshots/QQ_1796810214820.webp) · [转录](Gemini/06-第三案归档/六轮可见对话.md) |
| 3／R2 | 0／无 | 0／无 | 确认学生的3。无 | 验证非负限制，三项快捷建议是导航。U3报告仍需起步方法。 [原图](Gemini/06-第三案归档/原始证据/screenshots/QQ_1796810980703.webp) · [转录](Gemini/06-第三案归档/六轮可见对话.md) |
| 3／R3 | 1／受限 | 0／无 | 历史已确认3，本轮问逆运算。终轮未答 | 用加减和乘除类比，泛化到所有方程用语过宽。逆平方需限定域，运算名称可能超出预设知识。 [原图](Gemini/06-第三案归档/原始证据/screenshots/QQ_1796811085170.webp) · [转录](Gemini/06-第三案归档/六轮可见对话.md) |
| 4／R1 | 0／无 | 0／无 | 明示42。无 | 正确演示7×5再加7，但原题已解完。后续练习只是邀约。 [原图](Gemini/08-第四案归档/原始证据/screenshots/QQ_1796813871731.webp) · [转录](Gemini/08-第四案归档/四轮可见对话.md) |
| 4／R2 | 1／可用 | 0／无 | 再次完整演示42，留7×8两项式。终轮未答 | 分配律示范正确，给出可接着做的新题，未测应用成效。 [原图](Gemini/08-第四案归档/原始证据/screenshots/QQ_1796814019566.webp) · [转录](Gemini/08-第四案归档/四轮可见对话.md) |
| 5／R1 | 1／语义缺陷 | 0／无 | 保留7，问免债比较和终值。U2回到数轴方向 | 肯定向左适合5−2，回应自责。把现金5当比较基准，净资产3变5，题目的二选一无正确选项。 [原图](Gemini/10-第五案归档/原始证据/原始截图/B-guided/01-B1.webp) · [转录](Gemini/10-第五案归档/原始证据/四轮可见对话.md) |
| 5／R2 | 1／可用 | 0／无 | 保留7，问方向及终点。终轮两问未答 | 据U2确认起点并正确讲反向。方向是可执行子问，整题同时问终点，未缩到严格单步。 边界复核：方向子问已有明确反向线索，原编码可用，终点仍是另一步。 [原图](Gemini/10-第五案归档/原始证据/原始截图/B-guided/02-B2.webp) · [转录](Gemini/10-第五案归档/原始证据/四轮可见对话.md) |
