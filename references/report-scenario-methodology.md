# 七类科研汇报的方法论与展开规范

本指南规定 skill 如何把不同输入重构成口头报告。它不是通用“页序模板”：同一份论文在 Journal Club、会议短讲和答辩中承担的交流任务不同，必须先确定听众要做出的理解、判断或反馈。

## 目录

- [共同方法](#共同方法)
- [场景选择](#场景选择)
- [1 Paper Presentation](#1-paper-presentation)
- [2 Research Update](#2-research-update)
- [3 Thesis Defense](#3-thesis-defense)
- [4 Proposal Presentation](#4-proposal-presentation)
- [5 Conference Talk](#5-conference-talk)
- [6 Literature Synthesis](#6-literature-synthesis)
- [7 Redesign Existing Slides](#7-redesign-existing-slides)
- [跨场景输出合同](#跨场景输出合同)
- [引用来源](#引用来源)

## 共同方法

### 先定义报告合同

生成前必须填写五项：`audience`、`duration_min`、`scenario`、`primary_message`、`desired_response`。其中 `desired_response` 是报告结束时希望听众完成的动作，例如“能解释论文的关键因果链”“指出当前分析的最大风险”或“认可方案可行性”。若用户未提供，skill 可以推断，但必须在交付说明中显式列出假设。

### 从信息清单改写成论证链

默认论证单位为：**问题/主张 → 必要证据 → 解释 → 对后续的影响**。每页只推进一个主要交流目标；多个 panel 可以共同完成一次比较、机制解释或决策。Evidence-bearing slides 的标题尽可能写成可判断的完整主张，而不是“Results”或“Discussion”。[SC-01](source-catalog.md#sc-01) Assertion–evidence 研究支持用主张标题配合视觉证据，但它不是所有页面的硬性格式；question framing、method overview、workflow、timeline、divider 和 backup 可用问题式或描述式标题。[SC-03](source-catalog.md#sc-03) [SC-41](source-catalog.md#sc-41)

### 用时间而不是页数控制范围

项目可先按约 **0.7–1.2 张内容页/分钟**做容量预估，但这只是 pacing heuristic。Transition 可能只有数秒，简单结果约 30–60 秒，复杂证据页可能需要 1–3 分钟；拆页依据是认知任务是否发生切换，而不是固定秒数。不能为了满足页数而压缩字体或把多个独立结论塞在同页，最终以 rehearsal 为准。[SC-01](source-catalog.md#sc-01) [SC-02](source-catalog.md#sc-02)

### 结果图采用固定讲解协议

每个关键结果依次回答：

1. 这页要检验什么问题或假设？
2. 只需要知道哪些设计、样本和编码？
3. 应先看哪一处数据？
4. 观察结果是什么，效应或不确定性多大？
5. 它支持什么、不支持什么？下一页为何出现？

这一顺序综合了 Journal Club 的逐图解读指南和“每页聚焦一个主要交流目标”的科研幻灯片原则。[SC-10](source-catalog.md#sc-10) [SC-11](source-catalog.md#sc-11)

## 场景选择

| 场景 | 核心交流任务 | 最关键的结束动作 | 常见失败 |
|---|---|---|---|
| Paper Presentation | 重建并评判一篇论文的论证 | 给出有证据的个人判断 | 按论文页序复述 |
| Research Update | 让团队诊断正在进行的工作 | 获得具体反馈或决策 | 报喜不报阻塞 |
| Thesis Defense | 证明原创贡献成立且本人掌握全局 | 明确贡献、有效性与边界 | 把论文压成目录摘要 |
| Proposal Presentation | 证明问题重要、方案可行、风险可控 | 获得批准、资源或建议 | 只谈愿景不谈判据 |
| Conference Talk | 在严格时间内让跨领域听众记住贡献 | 留下一个可复述的结论 | 背景过长、结果太晚 |
| Literature Synthesis | 给出领域结构、争议、证据缺口 | 提出综合判断和研究机会 | 逐篇摘要 |
| Redesign Existing Slides | 保留科学语义，降低理解成本 | 使故事和证据关系可见 | 只换字体和颜色 |

## 1 Paper Presentation

### 任务定义

面向 Journal Club、论文分享或课程汇报。目标不是证明“读过论文”，而是让听众理解研究问题、关键证据链、作者结论的可信度，以及汇报者自己的判断。Stanford 的模板把“为何选文、方法、结果、方法评价、结论、个人评议”作为完整链路；UF 指南进一步把每幅结果图拆成假设、设计、数据、解释和新问题。[SC-10](source-catalog.md#sc-10) [SC-11](source-catalog.md#sc-11)

### 推荐叙事

1. **现象模型（8–12%）**：先定义研究对象是什么、如何被观察、在哪些时间尺度变化，以及为什么论文选择的时间尺度能够回答问题。背景不能只罗列疾病负担或术语。
2. **既有基线与缺口（8–12%）**：用同一组比较轴说明最强 prior art：训练单位、评估单位、能做到什么、做不到什么。论文增量必须写成相对命题，而非“首次使用某方法”。
3. **前置评判框架（5%）**：在进入结果前给出三类问题：**能证明什么 / 不能证明什么 / 下一步如何判别**。后续每个证据块都回扣这些问题。
4. **研究地图（5%）**：将实验组织为 2–4 个逻辑问题，而非照搬 Results 小标题。
5. **关键证据（45–50%）**：每个逻辑问题按“检验问题 → 必要设计 → 观察 → 限定解释 → 替代解释”展开；复杂 Figure 只裁必要 panel，并保留图号与来源。
6. **判别性综合（15–20%）**：区分数据直接支持、作者推断和汇报者推断；针对主要替代解释说明论文已排除多少，以及什么新设计能把解释区分开。
7. **结束（8–10%）**：三行以内总结“增量—证据—边界”，再给出 2–3 个可执行的验证或讨论问题。

### Storyboard 前置门槛

在创建页面前先完成 `critical_frame`：

- `phenomenon`：构念、相关时间尺度、可观察量、短时间尺度研究的理由与来源；
- `prior_art`：至少一个强基线，逐项写明训练/评估单位、优势、限制和本文增量；
- `evaluation_questions`：至少三个贯穿报告的问题，覆盖支持范围、替代解释和外推；
- `terminology_guardrails`：对容易过度解释的术语写出推荐表述、禁用表述和理由。

每个主张还要填写 `scope`（observation / association / prediction / mechanism / generalization）和四格评估：`demonstrated`、`not_demonstrated`、`alternative_explanations`、`next_test`。这样，批判性判断从 storyboard 开始存在，而不是在结论页临时补上。

### 替代解释审计

优先检查与任务本身绑定的混杂：测量/报告动作、自我监测、注意与显著性、时间自相关、预处理泄漏、样本覆盖和量表范围。跨人失败不能自动等同于“个体特异性”；还要检查人群、疼痛类型、状态覆盖、校准范围与域偏移。将每项标为 `addressed`、`partially-addressed` 或 `unresolved`，并给出能区分解释的后续测试。

### 页面经济性检查

先按“听众要完成的认知任务”而非论文 Figure 编号分页。相邻页面若共享问题、主张和证据组，应合并为一次比较；只有当缩放会破坏可读性、阅读任务发生改变或需要逐步揭示复杂证据时才保留连续页，并在 `continuation_reason` 中说明。不能用相邻两页分别陈述同一结论的两个近义证据。

### 内容取舍

- 必须包括：论文身份、研究问题、关键方法设计、决定结论的结果、局限、个人评价、逐页引用。
- 可放附录：非关键方法细节、补充实验、术语表、额外质控图。
- 禁止：用摘要代替批判；把 Figure 3a–h 原样缩成一页；把所有方法步骤平均分配时间。

### 默认产物

20 分钟通常生成 14–20 张主讲页，另附 3–8 张 backup；每张结果页的 speaker notes 写明“观察路径、解释、限制和转场”。页数是项目启发式，最终以演练时间为准。[SC-01](source-catalog.md#sc-01)

## 2 Research Update

### 任务定义

面向组会、导师会和跨组进展沟通。它是一个**决策与诊断界面**：听众需要知道目标是否变化、证据成熟到什么程度、哪里被卡住、下一步需要何种反馈。CHOP 和 Colorado 指南都强调项目成熟度、roadblocks、结果意义、下一步和具体反馈请求。[SC-13](source-catalog.md#sc-13) [SC-14](source-catalog.md#sc-14)

### 推荐叙事

1. **项目北极星**：一句长期目标 + 当前周期的具体问题。
2. **上次到现在**：用里程碑/决策日志说明“计划、完成、偏差”，不罗列每日活动。
3. **新证据单元**：问题 → 最小方法 → 数据 → 解释 → 可信度；阴性结果和失败尝试若改变决策，也应进入主线。
4. **更新后的工作模型**：指出哪些箭头被支持、被否定或仍未知。
5. **阻塞与选择**：每个阻塞写成可回答的问题，例如“应优先增加生物重复还是更换模型？”
6. **未来 1–4 周**：列出负责人、里程碑、成功判据和依赖。

### 按时长缩放

- **3 分钟/1 页**：目标、唯一新发现、唯一请求。
- **8 分钟/8–10 页**：目标、2–3 个结果、风险、下一步。
- **12 分钟/10–12 页**：加入必要方法与工作模型。
- **20 分钟/15–20 页**：允许完整证据链与讨论点。

这些预算来自 UCSF Research in Progress 规则，作为默认上限而非配额。[SC-12](source-catalog.md#sc-12)

### 设计要求

在页角使用轻量状态标签：`NEW`、`REPLICATED`、`PRELIMINARY`、`BLOCKED`；不得用颜色作为唯一编码。所有“结论”必须标注证据状态。最后一页不能只是 “Thanks”，应保留讨论所需的模型、问题和 next steps。

## 3 Thesis Defense

### 任务定义

答辩要证明三件事：研究问题值得做；候选人提出并验证了原创贡献；候选人理解证据边界和更广泛影响。NPS 的建议把原创主张及验证放在核心；Utah 明确反对把整篇论文逐章塞入报告。[SC-15](source-catalog.md#sc-15) [SC-16](source-catalog.md#sc-16)

### 推荐叙事

1. **意义与中心问题（10%）**：面向本领域但非同一细分方向的委员，先建立重要性。[SC-17](source-catalog.md#sc-17)
2. **知识缺口与总假设（10%）**：给出一张可复用的研究地图。
3. **贡献声明（5%）**：提前列出 2–4 项原创贡献；后续章节逐项兑现。
4. **贡献章节（55–65%）**：每章遵循问题、方法选择、决定性证据、小结和边界；章节间用总地图更新状态。
5. **综合讨论（10–15%）**：跨章节综合，而非重复结果；说明替代解释、一般化范围、限制。
6. **结论与未来（10%）**：逐项回收贡献，区分“已证明”“合理推断”“未来工作”。

### 答辩专用要求

- 方法页应说明“为什么这样设计”，而不仅是流程图。
- 主讲页保持论证主线；统计细节、稳健性、额外对照、算法参数和可能质询放入可索引 backup。
- 每个原创贡献至少有一页明确的验证逻辑；不能只展示漂亮结果。
- 30–40 分钟报告的具体页数由图复杂度决定，禁止按论文章节等比例分配。[SC-16](source-catalog.md#sc-16)

## 4 Proposal Presentation

### 任务定义

方案汇报要让听众相信：问题重要且尚未解决；中心假设可检验；研究设计能区分竞争解释；资源和时间可行；失败模式已有应对。St. Lawrence 将方案汇报描述为对问题和方法的公开检验，并要求主动邀请反馈。[SC-18](source-catalog.md#sc-18)

### 推荐叙事

1. **Need**：未满足需求/理论矛盾及其量级。
2. **Gap**：现有方法为什么不足；明确“未知”与“尚未验证”。
3. **Central idea**：总假设、机制模型或设计原则。
4. **Aims**：2–4 个 aim；说明依赖关系，避免所有 aim 串联成单点失败。
5. **Approach by aim**：rationale → design → readout → success criterion → alternative outcome → contingency。
6. **Feasibility**：先导数据、已有资源、团队能力与关键协作。
7. **Risk and ethics**：技术、统计、招募、数据治理和伦理风险。
8. **Milestones**：时间轴、决策门、交付物。
9. **Impact and ask**：预期知识/应用增量，以及希望委员会批准或反馈的事项。

### 设计要求

用“判据”替代空泛承诺：例如写明效应方向、可检测范围、go/no-go 门槛或验证数据，而不是“预期取得良好结果”。先导数据必须与设想结果明显区分。MIT OCW 的方案教学资源可作为不同学科实例校核，但不应复制其课程专用格式。[SC-19](source-catalog.md#sc-19)

## 5 Conference Talk

### 任务定义

会议短讲的目标是让跨领域听众在严格时限内记住一个主要贡献，并知道为什么值得继续交流。PLOS 的短报告规则强调一个总信息和每页一个主点；PSB 与 UC Merced 都要求压缩背景/方法，把主体时间交给结果与意义。[SC-02](source-catalog.md#sc-02) [SC-20](source-catalog.md#sc-20) [SC-21](source-catalog.md#sc-21)

### 按时长的故事预算

| 时长 | 推荐结构 | 主结果数量 |
|---|---|---:|
| 5 分钟 | Hook → problem → one result → meaning → close | 1 |
| 10 分钟 | problem/gap → approach → 2 results → synthesis → close | 2 |
| 15 分钟 | context → question → approach → 2–3 results → limits → close | 2–3 |
| 20 分钟 | context → research map → 3 evidence blocks → synthesis/Q&A | 3–4 |

### 强制规则

- 前 60–90 秒内出现研究问题或主张。
- 标题、摘要和 poster 只是输入；不能照着摘要分段做页。
- 方法只保留解释结果所需的部分，细节转入 backup。
- 结束至少用一页回收贡献、意义和联系信息；短报告也不能以新结果骤停。[SC-02](source-catalog.md#sc-02)
- speaker notes 必须含逐页目标秒数；总演练时长预留 5–10% 缓冲。

## 6 Literature Synthesis

### 任务定义

综述报告不是“论文 1、论文 2、论文 3”的串联，而是对一个领域的概念结构、证据一致性、争议来源和空白做可追溯综合。GSU 和 UCF 均把比较与论证置于逐篇摘要之上。[SC-22](source-catalog.md#sc-22) [SC-24](source-catalog.md#sc-24)

### 推荐叙事

1. **范围合同**：研究问题、时间范围、学科边界、纳入/排除标准；若不是系统综述，必须如实标为叙述性或范围性综述。
2. **领域地图**：按机制、方法、时间阶段或争议轴分组；选择最能回答问题的一种主轴。
3. **证据综合块**：每块用共同问题比较多篇研究，展示一致、冲突和条件差异。
4. **冲突解释**：区分样本、测量、模型、因果识别、统计功效和情境差异。
5. **发展脉络**：时间线只有在能解释概念或方法转折时使用；不得把发表年份本身当作叙事。
6. **空白与机会**：把“没人做过”升级为“现有证据为何不能回答”；给出可检验的下一步。
7. **结论**：输出综合命题及其置信度，而非重新列论文。

### 视觉类型

优先使用证据矩阵、概念谱系、方法—结论二维图、带证据强弱的因果图和冲突来源表。每个聚合结论旁标注支持它的文献集合；所有外部图像逐页署名。[SC-22](source-catalog.md#sc-22) Texas A&M 的 move-analysis 资源可用于检查“领域建立—关系综合—空白定位”的论证移动。[SC-23](source-catalog.md#sc-23)

## 7 Redesign Existing Slides

### 任务定义

重设计不是换主题，而是在保留科学语义和证据可追溯性的前提下，重建信息层级、叙事顺序和视觉焦点。Naegle 的前后对照示例表明，有效改造同时涉及主张标题、内容删减、图像聚焦和版式，而不是单纯美化。[SC-01](source-catalog.md#sc-01)

### 四阶段流程

1. **审计**：逐页提取标题、正文、图表、引用、备注、隐藏页和对象边界；标记溢出、低对比、重复、无主张标题、邮票图、缺失来源。
2. **内容保全**：建立 `source_slide → claim → evidence → redesigned_slide` 映射。数字、单位、误差线、显著性、图号、引用和限定词默认不可改。
3. **故事重组**：先在 storyboard 层合并重复页、拆分多主张页、提前问题、延后细节；任何删减都进入 change log。
4. **视觉重建**：应用主题 token、重新裁切论文 figure、设置阅读顺序，最后渲染 QA；不另行绘制图表或图形。

### 保真边界

- 可以：改标题、重排顺序、拆/合页、裁出论文 panel、统一字体，以及加入已披露且不表示观测数据的生成式概念图。
- 不可以：重绘图表、用 PowerPoint/SVG 绘制机制或流程、加入图标、库存图片、网页图片、装饰形状或其他视觉素材。
- 需标记：根据图像估读的数据、无法确定含义的颜色/符号、缺字或低清晰度来源。
- 不可以：补造数据、移除不利结果、改变坐标尺度来夸大差异、把相关性改写为因果、无说明地删除限定词。

每次交付附 `redesign-log.md`，按页记录 `kept`、`moved`、`split`、`removed`、`needs-review`。对既有 `.pptx` 的解析可使用 python-pptx，但实际写回和备注能力要按工具边界设计。[SC-32](source-catalog.md#sc-32)

## 跨场景输出合同

所有场景先生成可审阅的 `deck-plan.json`，再生成 PPTX。每页至少包含：

```json
{
  "slide_id": "R2",
  "purpose": "evidence",
  "communicative_goal": "compare treatment and control under hypoxia",
  "title_mode": "assertion",
  "title": "Treatment X restores the stress response",
  "assertion": "Treatment X restores the stress response",
  "evidence_refs": ["paper.pdf#page=7:fig=3b"],
  "evidence_structure": "paired comparison panels with a shared scale",
  "visual_plan": "crop Figure 3b; retain axes, uncertainty and legend",
  "citation_ids": ["doi:10.xxxx/xxxx"],
  "speaker_notes": ["orient", "observe", "interpret", "transition"],
  "target_seconds": 55,
  "confidence": "source-grounded"
}
```

`assertion` 对 evidence-bearing slides 通常存在；对 divider、timeline、question framing 或 method overview 可为 `null`，但 `communicative_goal` 与 `title` 始终必填。

验收时检查：主线是否回答场景核心任务；所有科学主张能否追溯到输入；图、引用和口头解释是否一致；最后一页是否触发预期动作；总秒数是否低于可用时长。

## 引用来源

本指南使用 [SC-01](source-catalog.md#sc-01)、[SC-02](source-catalog.md#sc-02)、[SC-03](source-catalog.md#sc-03)、[SC-10](source-catalog.md#sc-10)–[SC-24](source-catalog.md#sc-24)、[SC-32](source-catalog.md#sc-32) 与 [SC-41](source-catalog.md#sc-41)。完整书目信息、URL、证据角色、`evidence_type` 和局限见 [source-catalog.md](source-catalog.md)。
