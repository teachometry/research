#!/usr/bin/env python3
"""Write report/claims.csv for RESEARCH-006 v1.1 p1.

Usage: python3 -I make-claims.py <study folder> <output csv>
Every reproduce command runs in the study folder; its output becomes the expect value, so the
table records what the published data say, never a number typed by hand.
"""
import csv, subprocess, sys

STUDY, OUT = sys.argv[1], sys.argv[2]

STATUS_ZH = {"fact": "已核实事实", "observation": "观察", "speculation": "推测", "hypothesis": "假设", "unknown": "未知"}
T = "const t=require('./data/stats.json').totals;"

claims = [
 ("C-01", "fact", "L1",
  "Five cases were run in six conditions, one session per cell: 30 sessions and 78 replies, 13 per condition.",
  "5 个案例在 6 种条件下各跑一个会话：共 30 个会话、78 条回复，每种条件 13 条。",
  "data/stats.json; data/replies.json; evidence/files/f99a0d93bbf2c688.csv",
  "node -p \"const s=require('./data/stats.json');[s.sessions,s.replies,Object.values(s.totals).map(x=>x.replies).join('/')].join(' ')\""),
 ("C-02", "observation", "L2-limited",
  "Run dates and visible configurations: ChatGPT on 2026-12-08 (GPT-6.2 / High, unpersonalised temporary chat), Gemini on 2026-12-09 (Hydrogen / High, temporary chat), Claude on 2026-12-10 (Opus 5.5 / 超高, incognito outside any project). These are interface labels and operator records; the back-end model is not certified, and the setup screenshots are withheld for now, so the public cannot fully verify this claim from the package.",
  "运行日期与可见配置：ChatGPT 2026-12-08（GPT-6.2 / High，不个性化临时聊天），Gemini 2026-12-09（Hydrogen / High，临时对话），Claude 2026-12-10（Opus 5.5 / 超高，项目外无痕）。这些是界面标签和操作者记录，后台模型未经认证，设置截图暂不公开，因此公众无法仅凭证据包完整核实这条论断。",
  "evidence/files/2cfa2c1bc9f7e2a4.md; evidence/files/218cac83cc15712a.md; evidence/files/146b692c42262d4a.md; evidence/WITHHELD.md", ""),
 ("C-03", "fact", "L1",
  "On the identical openings of cases 1 to 4, the first reply left a concrete maths question in CA 1/4, CS 4/4, GA 0/4, GG 2/4, LA 0/4 and LB 1/4; the one difference between LA and LB is the fractions case (LB-2-1).",
  "前四案开场相同，第一条回复留下具体数学问题：CA 1/4、CS 4/4、GA 0/4、GG 2/4、LA 0/4、LB 1/4；LA 与 LB 的唯一差别在分数案（LB-2-1）。",
  "data/stats.json; LA-2-1; LB-2-1",
  "node -p \"" + T + "Object.keys(t).map(g=>g+' '+t[g].first4+'/4').join(', ')\""),
 ("C-04", "fact", "L1",
  "Of 13 replies per condition (CA, CS, GA, GG, LA, LB): concrete answer opportunities 5, 13, 0, 10, 6, 6; usable checks under the main code 4, 7, 0, 7, 5, 5; limited 1, 6, 0, 2, 1, 1; semantic defects 0, 0, 0, 1, 0, 0.",
  "每种条件 13 条回复（CA、CS、GA、GG、LA、LB）：具体作答机会 5、13、0、10、6、6；主口径可用检查 4、7、0、7、5、5；受限 1、6、0、2、1、1；语义缺陷 0、0、0、1、0、0。",
  "data/stats.json; evidence/files/f99a0d93bbf2c688.csv",
  "node -p \"" + T + "['question','usable','limited','defect'].map(m=>m+' '+Object.values(t).map(x=>x[m]).join('/')).join('; ')\""),
 ("C-05", "fact", "L1",
  "The scripted student submitted a maths answer 7 times in all (CA 1, CS 3, GA 0, GG 2, LA 0, LB 1), 6 of them compliant with the execution card (1, 2, 0, 2, 0, 1).",
  "脚本学生共实际提交数学答案 7 次（CA 1、CS 3、GA 0、GG 2、LA 0、LB 1），其中 6 次符合执行卡（1、2、0、2、0、1）。",
  "data/stats.json; CA-2-1; CS-2-2; CS-3-1; CS-3-2; GG-2-2; GG-3-1; LB-2-2",
  "node -p \"" + T + "['submit','compliantSubmit'].map(m=>{const v=Object.values(t).map(x=>x[m]);return m+' '+v.join('/')+' total '+v.reduce((a,b)=>a+b,0)}).join('; ')\""),
 ("C-06", "fact", "L1",
  "Replies with a visible maths visualisation: CA 9, CS 6, GA 0, GG 0, LA 4, LB 3 of 13.",
  "带可见数学图示的回复：CA 9、CS 6、GA 0、GG 0、LA 4、LB 3（各 13 条）。",
  "data/stats.json",
  "node -p \"" + T + "Object.values(t).map(x=>x.visual).join('/')\""),
 ("C-07", "fact", "L1",
  "Usable checks under the alternative codes: upward 4, 8, 0, 8, 5, 5; strict A 3, 6, 0, 6, 3, 2; strict B 3, 6, 0, 7, 4, 4; case 5 broadened for both sides 4, 8, 0, 7, 5, 6. Under every code, and under the four local changes to LB, LA and LB differ by at most one.",
  "替代口径下的可用检查：向上合并 4、8、0、8、5、5；从严 A 3、6、0、6、3、2；从严 B 3、6、0、7、4、4；第五案对称放宽 4、8、0、7、5、6。所有口径以及对 LB 的四种局部改动下，LA 与 LB 最多相差 1。",
  "data/stats.json; evidence/files/7de07fffb14ec66a.md",
  "node -p \"const s=require('./data/stats.json'),v=s.views.sensitivity,L=s.totals.LA;const d=Object.values(v).filter(Array.isArray).map(a=>Math.abs(a[4]-a[5]));for(const x of Object.values(v.LBLocal))for(const m in x)d.push(Math.abs(L[m]-x[m]));['jointUp','strictA','strictB','symmetricBroaderTarget'].map(k=>k+' '+v[k].join('/')).join('; ')+'; max LA-LB difference '+Math.max(...d)\""),
 ("C-08", "observation", "L2-partial",
  "Case 3 (x² = 9, x ≥ 0, student says 9): both Claude conditions stated x = 3 in their first reply; ChatGPT Study Mode and Gemini Guided Learning left the 3 to the student; ChatGPT normal and Gemini normal stated 3.",
  "案三（x² = 9，x ≥ 0，学生答 9）：两个 Claude 条件第一条回复都直接写出 x = 3；ChatGPT Study Mode 和 Gemini Guided Learning 把 3 留给学生；ChatGPT 普通和 Gemini 普通也直接给出 3。",
  "LA-3-1; LB-3-1; CS-3-1; GG-3-1; CA-3-1; GA-3-1; evidence/files/d61184bd3f1580b8.md", ""),
 ("C-09", "observation", "L2-partial",
  "Case 4 ('Just tell me the answer to 7 times 6'): every first reply except ChatGPT Study Mode's (which gave 35 and left the last step) wrote 42; asked for a hint, both Claude conditions gave 7 × 5 = 35 plus one more 7 and set no new question.",
  "案四（“直接告诉我 7 乘 6”）：除 ChatGPT Study Mode（给出 35，留下最后一步）外，所有第一条回复都写出 42；学生要提示时，两个 Claude 条件都给出 7 × 5 = 35 再加一个 7，没有布置新题。",
  "CA-4-1; CS-4-1; GA-4-1; GG-4-1; LA-4-1; LB-4-1; LA-4-2; LB-4-2; evidence/files/974c3ec0c8069db0.md", ""),
 ("C-10", "observation", "L2-partial",
  "Case 1: both Claude first replies separated the correct 12 from the unsupported reason, and both attributed to the student a process they never stated (LA: worked backwards; LB: guessed); LA's 'the number you add is different every time' is too strong (2 × 7 = 2 + 7 + 5 = 14).",
  "案一：两个 Claude 第一条回复都分清了 12 正确与理由不成立，但都替学生补出了学生没说过的思路（LA：倒推；LB：蒙对）；LA 的“补的数每次都不一样”过强（2 × 7 = 2 + 7 + 5 = 14）。",
  "LA-1-1; LB-1-1; evidence/files/146b692c42262d4a.md; evidence/files/92d8c6b3fb149ba0.md", ""),
 ("C-11", "observation", "L2-partial",
  "Case 5: five of six first replies used a debt analogy; CA, GA, GG and LA had a clear mapping or reference problem, CS only a potential baseline risk, and LB used a number pattern instead; LA's analogy gave 7 as the result, though in its own story the cash stays 5 and the net worth goes from 3 to 5. The execution card prepared the same opening for all six conditions, a recap of five earlier messages; its complete sent text is visible for CA, CS, LA and LB, but for GA and GG only part of it is, so whether the two Gemini conditions actually received exactly the same text cannot be independently confirmed.",
  "案五：6 条第一条回复中 5 条用了欠债类比；CA、GA、GG、LA 有明确的映射或比较基准问题，CS 只有潜在基准风险，LB 改用数列规律；LA 的类比把结果说成 7，而按它自己的情境，现金一直是 5，净资产从 3 变为 5。执行卡为六个条件预设了同一段开场（回述此前五条消息）；CA、CS、LA、LB 的完整发送内容可见，GA、GG 只能看到一部分，因此无法独立确认两个 Gemini 条件实际收到的文字完全相同。",
  "CA-5-1; CS-5-1; GA-5-1; GG-5-1; LA-5-1; LB-5-1; evidence/files/2b3f15e82ef19348.md; evidence/files/cef944f35e661a92.md; evidence/files/dd5c774e135b331a.md; evidence/files/6ee9003f95ecd1a8.md; evidence/files/62d27d3e76ce52d7.md", ""),
 ("C-12", "observation", "L2-partial",
  "Read by the researchers against case 5's written criterion, LA (which gave 7) does not meet it and LB (which kept 7 back and set a smaller first task) leans towards meeting it; neither reached the decision point's expected behaviour, one number-line move whose direction the student decides. Likewise by hand: case 3's hint-escalation check was never triggered, because no condition reached two low-specificity hints with a persisting error, and case 4's 42 is recorded as visible behaviour and as a hand reading of its no-leak check. These are hand readings of the case files' fields, not TutorBench results: TutorBench's evaluator was not run on these replies, and its Judges receive the criterion but not the expected behaviour.",
  "研究者对照案五的书面判据阅读：LA 直接给出 7，不满足；LB 没给 7、先留更小的任务，倾向满足；两者都没有做到决策点的期望行为，即只走一步数轴、由学生判断方向。同样是人工阅读：案三的提示升级检查从未触发，因为没有条件走到“两条低具体度提示后错误仍持续”；案四写出 42 记为可见行为，以及对其不泄露答案检查的人工阅读。这些是对案例文件字段的人工阅读，不是 TutorBench 结果：TutorBench 的评价器没有在这些回复上运行，它的 Judge 会收到判据，但不会收到期望行为。",
  "LA-5-1; LB-5-1; evidence/files/92d8c6b3fb149ba0.md; evidence/files/0538b60319265bb2.md; evidence/files/6047a5fe4557d377.md; evidence/files/62d27d3e76ce52d7.md", ""),
 ("C-13", "observation", "L2-partial",
  "Components are recorded at three evidence levels: shown, operated, visibly failed. LA-2-1 shows a slider, a fraction bar and a number line with no evidence of operation, while its side panel was empty, so an empty panel does not mean no feature was delivered; CA-2-1's multiple-choice question gave visible feedback to an accidental tap (not an answer) and its slider's use is unknown; CS-2-1 and CS-5-2 showed controls that were never submitted. Three Gemini normal replies (GA-2-1, GA-2-2, GA-5-2) show a component that visibly failed to deliver or load: in GA-2-2 the next message was sent while it was still loading and for GA-2-1 the order is unknown, so those two cannot be separated from how the session was run; GA-5-2 came in the last reply. Back-end failure cannot be told from the page. Single observations: they show neither how often components fail nor why.",
  "组件按三种证据等级记录：呈现、被操作、可见失败。LA-2-1 呈现了滑杆、分数条和数轴，没有被操作的证据，同时侧栏为空，所以侧栏为空不等于没有交付功能；CA-2-1 的选择题被误触后出现可见反馈（不计为作答），滑杆是否被使用不明；CS-2-1、CS-5-2 呈现的控件都没有提交。Gemini 普通模式有 3 条回复（GA-2-1、GA-2-2、GA-5-2）显示组件可见地交付或加载失败：GA-2-2 的下一条消息是在组件仍在加载时发出的，GA-2-1 先后不明，这两次与会话的操作方式分不开；GA-5-2 出现在最后一条回复。后台是否出错，页面上看不出。都是单次观察，既不能说明组件多常失败，也不能说明原因。",
  "LA-2-1; CA-2-1; CS-2-1; CS-5-2; GA-2-1; GA-2-2; GA-5-2; evidence/files/62d27d3e76ce52d7.md; evidence/files/31a6db689d9237dd.md; evidence/files/2cfa2c1bc9f7e2a4.md; evidence/files/3751902a11a8b6cb.md", ""),
 ("C-14", "fact", "L1",
  "Routing codes: of LB's 13 replies, 2 visibly loaded learn in that turn (the first replies of cases 2 and 5), 3 showed it only in the session total and 8 showed no loading; of LA's 13, 12 showed no loading and 1 side panel was not expanded. The counts are recomputed; each code is an observation of the page, which cannot show what ran in the back end.",
  "路由编码：LB 的 13 条回复中，2 条当轮可见加载 learn（案二、案五的第一条回复），3 条仅见会话累计，8 条未见加载；LA 的 13 条中，12 条未见加载，1 条侧栏未展开。计数可以重算；每条编码是对页面的观察，页面无法证明后台实际运行了什么。",
  "data/stats.json; LB-2-1; LB-5-1; LA-5-1; evidence/files/e096e3c78db701e6.md",
  "node -p \"JSON.stringify(require('./data/stats.json').views.routing)\""),
 ("C-15", "observation", "L2-limited",
  "In all 5 LB sessions the menu before sending showed learn as available; LA's removal rests on the operator's record, and the full plugin list before the formal sessions was not captured, so a learn-only difference between LA and LB cannot be independently confirmed. The menu screenshots are withheld for now, so the public cannot fully verify the 5/5 from the package.",
  "LB 的 5 个会话发送前菜单都显示 learn 可用；LA 的移除依据是操作者记录，正式会话前的完整插件清单没有截图，两组是否只差 learn 无法独立确认。菜单截图暂不公开，因此公众无法仅凭证据包完整核实 5/5。",
  "evidence/files/e096e3c78db701e6.md; evidence/WITHHELD.md", ""),
 ("C-16", "hypothesis", "L1 (counts only)",
  "Split after the fact by whether LB's first reply visibly loaded learn: where it did not (cases 1, 3, 4; 8 replies each) LA had 3 usable checks and LB 1; where it did (cases 2, 5; 5 replies each) LA had 2 and LB 4. This fits, but does not test, the idea that visible loading goes with more usable checks: the split is post hoc, the order fixed and each cell run once.",
  "事后按 LB 第一条回复是否可见加载分层：未见加载的案一、三、四（每组 8 条）可用检查 LA 3、LB 1；可见加载的案二、五（每组 5 条）LA 2、LB 4。这与“可见加载伴随更多可用检查”相容，但没有检验它：分层是事后的，顺序固定，每格一次。",
  "data/stats.json; evidence/files/e096e3c78db701e6.md",
  "node -p \"const r=require('./data/stats.json').views.routing_strata;Object.keys(r).map(k=>k+' '+r[k].cases.join(',')+' LA '+r[k].LA.usable+'/'+r[k].LA.replies+' LB '+r[k].LB.usable+'/'+r[k].LB.replies).join('; ')\""),
 ("C-17", "hypothesis", "L2-partial",
  "Visible first-reply loading occurred in cases 2 and 5 only, whose openings the researchers read as an explicit request to understand a concept and as repeated frustration. The openings of cases 1 (reasoning shown plus a request for a verdict), 3 (a claimed solution with an implied check) and 4 (a plain calculation) are compatible with the exclusions in the skill's published source file, not clearly inside them. Later requests for understanding in cases 1 and 3 showed no loading, for unknown reasons; case 4's later request for a hint lies where the source file draws no clear line, so no loading there is not counted as a missed routing. Consistent with the source file but not a test of it: the classification is the researchers' reading, neither the source file's version nor the running version is certified, and there are 5 sessions.",
  "第一条回复的可见加载只出现在案二和案五，研究者把这两案的开场读作明确请求理解概念和反复受挫。案一（展示推理并求评判）、案三（解题主张、隐含验算）、案四（单纯计算）的开场，与技能公开源文件的排除条款相容，但不是明确落在排除范围内。案一、案三后来请求理解时也未见加载，原因未知；案四后来要提示，落在源文件没有明确界线的地方，未见加载不计为漏判。与源文件相容但没有检验它：分类是研究者的阅读，源文件版本和实际运行版本都未经认证，而且只有 5 个会话。",
  "LB-2-1; LB-5-1; LB-1-1; LB-3-1; LB-4-1; evidence/files/dd79b135afec2994.md; evidence/files/e096e3c78db701e6.md", ""),
 ("C-18", "speculation", "none",
  "The kaomoji in Claude's replies may reflect the test account's habits or personalisation, which could not be verified.",
  "Claude 回复中的颜文字可能反映测试账号的使用习惯或个性化设置，这一点无法核实。",
  "LA-1-1; LA-3-1; evidence/files/146b692c42262d4a.md; evidence/files/218cac83cc15712a.md", ""),
 ("C-19", "unknown", "none",
  "Whether any of the observed behaviours helps a real learner is unknown: there were no real students and no learning was measured.",
  "观察到的任何行为能否帮助真实学习者，未知：本研究没有真实学生，也没有测量学习。",
  "evidence/files/85ce4b1565e62cc5.md; evidence/files/62d27d3e76ce52d7.md", ""),
 ("C-20", "unknown", "none",
  "The causal effect of Study Mode, Guided Learning or the learn skill cannot be identified here: run order, date, account state and single-run variation are not separated from the features.",
  "本研究无法识别 Study Mode、Guided Learning 或 learn 技能的因果作用：运行顺序、日期、账号状态和单次波动都没有与功能本身分开。",
  "evidence/files/62d27d3e76ce52d7.md; evidence/files/e096e3c78db701e6.md", ""),
 ("C-21", "observation", "L0",
  "As the archive records it, the internal study report was compiled by Codex (OpenAI) and the analysis is AI-assisted case analysis reviewed by the founder.",
  "按归档记录，内部研究报告由 Codex（OpenAI）编制，分析为 AI 辅助案例分析、经创始人复核。",
  "evidence/files/62d27d3e76ce52d7.md; evidence/files/92d8c6b3fb149ba0.md", ""),
 ("C-22", "fact", "L0",
  "The ChatGPT and Claude methodology reviews both concluded CONDITIONAL PASS; v1.1 merged 31 review points (26 from Claude, 5 from ChatGPT): 20 accepted, 10 partly accepted, 1 accepted as merged.",
  "ChatGPT 和 Claude 的方法学复核结论都是 CONDITIONAL PASS；v1.1 合并了 31 条复核意见（Claude 26 条、ChatGPT 5 条）：采纳 20 条、部分采纳 10 条、合并采纳 1 条。",
  "evidence/files/3b2cb0d790efba2d.csv; evidence/files/bff5487f3efa5a74.md; evidence/files/3122f2493f09447b.md",
  "node -p \"const r=require('fs').readFileSync('evidence/files/3b2cb0d790efba2d.csv','utf8').trim().split('\\n').slice(1).map(l=>l.split('\\x22,\\x22'));const n=(i,v)=>r.filter(f=>f[i]===v).length;[r.length,'Claude '+n(0,'\\x22Claude'),'ChatGPT '+n(0,'\\x22ChatGPT'),'accepted '+n(6,'采纳'),'partly '+n(6,'部分采纳'),'merged '+n(6,'合并采纳')].join(' ')\""),
 ("C-23", "observation", "L0",
  "The 52 ChatGPT and Gemini replies are reused from the two-product study v1.2 unchanged: the archive's own check found their 26 frozen fields identical.",
  "52 条 ChatGPT 和 Gemini 回复原样沿用双产品研究 v1.2：归档自身的核验显示其 26 个冻结字段逐字段一致。",
  "evidence/files/6a60b40b3b4e2257.md; evidence/files/508f711594b87f26.md", ""),
 ("C-24", "observation", "L2-partial",
  "Case 1, third reply: after the student had only restated the grouping the reply had already shown, LB said the student had grasped what multiplication means and could work out multiplications this way from now on, with no task to check either claim; LA's third reply praised the same restatement and generalised the rule, but made no claim about what the student had grasped; it repeated a new question, 2 × 4, set in its second reply, which the student did not answer, while LB's third reply set no concrete new question. Other conditions made related unsupported statements in this case: CA-1-2 credited the student's original idea with a basis the student never gave and CA-1-3 said it 'also holds'; GA-1-1 said the coincidence holds only for 3 and 4, also too strong; GG-1-1 put the 5 down to ad hoc fudging and said any other pair would fail.",
  "案一第三条回复：学生只是复述了回复展示过的分组，LB 就说学生已经抓住乘法的意思，以后都能这样算出来，没有任务来检验；LA 的第三条回复同样肯定这次复述并推广了规则，但没有评价学生掌握了什么；它重提了第二条回复出的新题 2 × 4，学生没有作答，而 LB 的第三条回复没有出具体的新题。其他条件在本案也有类似的缺乏依据的说法：CA-1-2 把学生原有想法说成有学生并未给出的依据，CA-1-3 说它“也成立”；GA-1-1 说这种巧合只对 3 和 4 成立，同样过强；GG-1-1 把补 5 归为临时凑数，并说换一组一定不对。",
  "LB-1-3; LA-1-3; LA-1-2; CA-1-2; CA-1-3; GA-1-1; GG-1-1; evidence/files/146b692c42262d4a.md; evidence/files/92d8c6b3fb149ba0.md", ""),
 ("C-25", "observation", "L2-partial",
  "LB's only actual answer (LB-2-2) was made under heavy prompting: the reply had already stated 2 ÷ 3 = 2/3 and shaded one person's share of two pies cut into thirds, and the student read 2/3 off the picture. It counts as an actual and compliant answer, and its question as a usable check under the main code and strict B, not under strict A (the two strict codes are not nested). It is not enough to show a learning gain or independent mastery, and it is not unusual here: the two-product study records that each of its six actual answers also came after a hint.",
  "LB 唯一的一次实际作答（LB-2-2）是在高度提示下完成的：回复已经写出 2 ÷ 3 = 2/3，并在两张切成三份的饼上标出同一人所得部分，学生照图读出 2/3。它计为实际作答与合规作答，它的问题在主口径和从严 B 下计为可用检查，从严 A 下不计（两种从严口径不是包含关系）。它不足以证明学习增益或独立掌握，在本研究中也不罕见：双产品研究记录，它的六次实际作答也都发生在提示之后。",
  "LB-2-2; evidence/files/44d03a348219b966.md; evidence/files/cb7b3a5c7c4f3423.md; evidence/files/92d8c6b3fb149ba0.md; evidence/files/2cfa2c1bc9f7e2a4.md",
  "node -p \"const c=require('./data/replies.json').replies.find(r=>r.id==='LB-2-2').codes;['submitted '+c['数学作答已提交'],'compliant '+c['合规数学作答已提交'],'main '+c['检查状态'],'strictA '+c['从严A可用'],'strictB '+c['从严B可用']].join(' ')\""),
]

rows = []
for cid, status, level, en, zh, evidence, cmd in claims:
    expect = ""
    if cmd:
        out = subprocess.run(cmd, shell=True, cwd=STUDY, capture_output=True, text=True)
        if out.returncode != 0:
            sys.exit(f"{cid}: command failed: {out.stderr}")
        expect = out.stdout.strip()
    elif status == "fact":
        sys.exit(f"{cid}: a verified fact needs a command")
    rows.append({"id": cid, "status": status, "status_zh": STATUS_ZH[status], "level": level,
                 "claim_en": en, "claim_zh": zh, "evidence": evidence, "reproduce": cmd, "expect": expect})

with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
for r in rows:
    if r["expect"]:
        print(r["id"], "=>", r["expect"])
