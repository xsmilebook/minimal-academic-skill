# Slide Skill 设计与具体实现规范

本文件定义一个面向科研工作者、以**可编辑 PPTX + speaker notes**为主输出的 evidence-informed Codex skill。系统目标是降低听众理解科学主张与证据的成本，同时不牺牲科学完整性。所有 `P` 级“项目决定”均是可配置的工程选择；认知/感知证据、科研实践和工具能力分别标注来源。

## 目录

- [产品边界](#产品边界)
- [Skill 目录与渐进披露](#skill-目录与渐进披露)
- [输入与输出合同](#输入与输出合同)
- [端到端流水线](#端到端流水线)
- [组件和版式 API](#组件和版式-api)
- [素材、裁图与引用](#素材裁图与引用)
- [既有幻灯片重设计](#既有幻灯片重设计)
- [质量保证](#质量保证)
- [评测体系](#评测体系)
- [Git、CI 与发布](#gitci-与发布)
- [安全与科研诚信](#安全与科研诚信)
- [里程碑与完成定义](#里程碑与完成定义)
- [引用来源](#引用来源)

## 产品边界

### 必须支持

- 七类路由：Paper Presentation、Research Update、Thesis Defense、Proposal Presentation、Conference Talk、Literature Synthesis、Redesign Existing Slides。
- Paper MVP 输入：单篇 PDF、可选 Markdown/纯文本 notes，以及带完整生成记录的 PNG/JPEG 概念图。
- 输出：可编辑 `.pptx`、逐页 speaker notes、`deck-plan.json`、`citations.json`、渲染 PDF/PNG、QA 报告。
- 创建 job 时明确选择 `zh-CN` 或 `en-US`；所选语言控制可见文字、notes 和字体。
- 所有科学主张和图像都能追溯到论文裁切或已披露的生成式 figure。

### 明确不做

- 不从缺失数据推造结果，不为“好看”改变坐标或结论。
- 不重新绘制、矢量化或改造论文 figure；只做提取、裁切与拆分。
- 不承诺任意 PPTX 像素级 round-trip；SmartArt、OLE、宏、嵌入视频和第三方字体需降级或人工确认。
- 不把 AI 生成的概念图当作实验数据，也不使用库存图片、图标、网页图片、装饰图形或其他外部视觉元素。

## Skill 目录与渐进披露

OpenAI 内置 Skill Creator 规定 skill 使用简洁 `SKILL.md` 作为入口，并把确定性代码、详细知识和输出资源分别放入 `scripts/`、`references/`、`assets/`。[SC-29](source-catalog.md#sc-29) 本项目采用以下结构：

```text
minimal-academic-slides/
├─ SKILL.md                         # 路由、工作流、强制 QA；控制在 500 行内
├─ agents/openai.yaml               # UI 元数据与默认提示
├─ references/
│  ├─ report-scenario-methodology.md
│  ├─ minimal-scientific-slide-design.md
│  ├─ skill-architecture-and-implementation.md
│  └─ source-catalog.md
├─ assets/
│  ├─ themes/minimal-science.yaml
│  └─ examples/                     # 小型离线输入；不存受限论文全文
├─ scripts/
│  ├─ ingest/                       # PDF/PPTX/DOCX/图表解析
│  ├─ plan/                         # 场景路由、storyboard schema
│  ├─ figures/                      # PDF 渲染、panel 裁切、标注
│  ├─ pptx/                         # 组件、布局、备注、引用写入
│  ├─ qa/                           # overflow、对比度、引用、渲染
│  └─ cli/                          # 单一命令入口
├─ schemas/                         # JSON Schema
├─ tests/
│  ├─ unit/
│  ├─ fixtures/
│  ├─ golden/
│  └─ evals/
├─ examples/                        # 可公开的端到端样例
└─ dist/                            # 生成物；Git 忽略
```

`SKILL.md` 只回答“何时触发、按什么顺序做、哪些检查不可跳过”，并直接链接三份参考指南。详细版式参数不得在多个文件复制，统一从主题 YAML 和本规范读取。Skill 可按目录或 ZIP 上传并版本化。[SC-30](source-catalog.md#sc-30)

## 输入与输出合同

### `job.yaml`

```yaml
scenario: paper-presentation
language: zh-CN  # use en-US for a fully English deck
duration_min: 20
audience: "跨方向实验室成员"
primary_message: null              # 缺省时从输入推断并请求确认/显式记录
desired_response: "理解关键证据并讨论局限"
output:
  pptx: true
  notes: true
  pdf: true
theme: assets/themes/minimal-science.yaml
inputs:
  - path: inputs/paper.pdf
    role: primary-source
  - path: inputs/notes.md
    role: author-notes
  - path: inputs/generated-concept.png
    role: generated-figure
    generation:
      tool: imagegen
      model: null
      prompt: "Conceptual mechanism; no observed data"
      reviewed: true
      represents_observed_data: false
constraints:
  preserve_original_figure_colors: true
  max_main_slides: 20
```

所有路径先解析为工作区内绝对路径；远程 URL 必须下载到工作区缓存后处理。缺失 `duration_min` 或 `scenario` 时可从用户语义推断，低置信度则在 `assumptions.md` 中记录。

### 中间表示

项目决定：内容推理与 PPTX 绘制之间使用版本化 `DeckPlan`。核心对象：

- `SourceRecord`：页码/幻灯片号、DOI/URL、许可、提取方式。
- `CriticalFrame`：现象与时间尺度、既有基线、贯穿报告的评判问题和术语护栏。
- `Claim`：文本、证据来源、范围，以及“证明/未证明/替代解释/下一步测试”评估。
- `FigureAsset`：只允许来自主论文或参考文献、带 `figure_ref` 的 `paper-figure-crop`，或带 generation record 的 `generated-figure` 进入 slide panel。
- `VisualRequest`：当参考文献图尚未在本地可用时，记录 citation ID、精确 Figure/panel、用途、裁切要求与 `user-action-required` 状态。
- `SlidePlan`：主要交流目标、section role、claim IDs、标题模式、可选 assertion、dominant evidence structure、内容组、必要拆页理由、视觉计划、notes、目标秒数、引用。
- `DeckPlan`：场景、受众、总主张、叙事段落、主题和版本。

生成器只接受通过 JSON Schema 验证的 `DeckPlan`。1.2 版在 1.1 的批判框架上增加 `section_role` 与背景视觉合同：`background` / `prior-art` 页必须使用已审阅的论文图，或给出精确 `visual_request`；1.0/1.1 仅作兼容。

### 交付目录

```text
dist/<job-id>/
├─ presentation.pptx
├─ presentation.pdf
├─ deck-plan.json
├─ citations.json
├─ assumptions.md
├─ qa-report.html
├─ renders/slide-001.png
├─ assets-manifest.json
└─ redesign-log.md               # 仅 redesign 场景
```

## 端到端流水线

### 0. Preflight

检测 Python、Node、字体、渲染器和输入可读性；记录版本。PDF 解析使用 PyMuPDF 的文本、图像和页面渲染能力。[SC-33](source-catalog.md#sc-33) 若 LibreOffice 不存在，PPTX 仍可生成，但 PDF 兼容性检查标记为 `not-run`；LibreOffice Impress 仅是可选验证后端。[SC-34](source-catalog.md#sc-34)

### 1. Ingest

- PDF：提取页面文本、图注候选、嵌入图像和页面 PNG；页面 PNG 只能作为裁切源，不能直接进入 slide。
- Reference figure：本地已有的出版者/论文 Figure 以 `reference-figure` 输入注册，必须提供 DOI/URL、原始 Figure/panel、来源标题和已知许可；它仍需经过 panel 裁切审阅。
- Generated figure：验证 raster 文件、生成工具、prompt、人工复核和 `represents_observed_data: false`。
- Notes：区分用户主张、待办、口头素材和不可公开信息。

每条内容都保留 provenance pointer，例如 `paper.pdf#page=7&bbox=...`，解析失败不得静默跳过。

### 2. Scenario route

按 `scenario` 载入对应方法章节，只加载需要的参考文件。路由器输出时长预算、叙事骨架、必要页类型、附录策略和场景 rubric。七类结构由 [report-scenario-methodology.md](report-scenario-methodology.md) 定义。

### 3. Evidence map

先构建“现象与时间尺度—既有基线—研究问题—主张—证据—替代解释—判别性测试”图，再写页面。合并重复主张，标记相互冲突的数据，区分：

- `source-explicit`：来源直接表述；
- `source-supported`：可由来源合理综合；
- `user-provided`：用户 notes 或未发表数据；
- `skill-inference`：生成阶段推断，必须在 notes/assumptions 中标注；
- `unsupported`：不得进入主讲结论。

### 4. Storyboard

生成 `DeckPlan`，计算每段和每页目标秒数。每页只设一个主要交流目标；evidence-bearing slides 默认采用 assertion title，question framing、method overview、timeline、divider 和 backup 可使用问题式或描述式标题。多个 panel 可以共同组成一个 dominant evidence structure。[SC-01](source-catalog.md#sc-01) [SC-41](source-catalog.md#sc-41) 背景页也必须视觉溯源：优先选择参考文献中直接展示现象、基线模型或研究设计的 Figure/panel；若图未在本地，写出精确 `visual_request`，不得以通用示意图替代。然后运行页面经济性检查：相邻同 `content_group` 页面必须合并，或由后一页的 `continuation_reason` 说明独立阅读任务。若总时间超限，按优先级移动到 backup，而不是缩字。逐页时间是 pacing heuristic，最终由 rehearsal 校准。Storyboard 是内容审批点；自动模式可继续，但仍保存 diffable JSON。

### 5. Asset preparation

选择、裁切、转码、去外部空白和生成预览；禁止使用生成式修复重建科学数据。Figure planner 先声明 audience task（定位、比较、排序、估计、看分布或追踪路径），再决定 panel 组合与拆页。不得添加箭头、框、遮罩、图标或 SVG，也不得从数值重新绘图。每个资产写入来源类型和处理链。Graphical perception 与视觉数据沟通的判断依据见 [SC-46](source-catalog.md#sc-46) 和 [SC-47](source-catalog.md#sc-47)。

### 6. PPTX composition

项目决定：**Node + PptxGenJS 只写入文字、允许的 figure 图片和 speaker notes**；不得调用形状、图表、图标或绘图 API。官方文档支持 `slide.addNotes()`。[SC-31](source-catalog.md#sc-31) **Python 负责 PDF 解析、裁切与确定性 QA**。两侧只通过 JSON/文件清单通信。

### 7. Render and inspect

优先使用本机 PowerPoint/LibreOffice 或稳定渲染后端导出 PDF，再将每页转为 PNG。运行几何检查、对比度检查、文本溢出检查、图像清晰度检查、引用检查和视觉 montage 审阅。发现问题后修改源计划或组件，重新完整渲染。

### 8. Package

写入 PPTX notes、文档属性和生成版本；交付源计划、引用和 QA，而不仅是二进制 PPTX。最终输出不得依赖临时绝对路径。

## 组件和版式 API

组件必须纯函数化：相同输入和主题产生相同几何结果。禁止在业务代码中散落字体、颜色和字号。

```ts
type SlideContext = {
  slide: pptxgen.Slide;
  theme: ThemeTokens;
  citations: CitationRecord[];
  notes: SpeakerNoteBlock;
};

addTitle(ctx, { text, mode: "assertion" | "question" | "descriptive", kicker? });
addFigurePanel(ctx, { assetId, crop, label?, altText });
addComparisonGroup(ctx, { panels, sharedScale });
addTakeaway(ctx, { text, confidence? });
addCitationFooter(ctx, { citationIds });
addSpeakerNotes(ctx, notes);
```

### 最小组件集

- Cover、三类 title、text-only、figure panel、comparison group、figure-text、takeaway、citation footer。
- 可见元素白名单只有 text 与 image；image 来源白名单只有 `paper-figure-crop` 与 `generated-figure`。
- 每个组件声明：所需数据、最小/最大尺寸、文本容量、无障碍字段、溢出策略。
- 布局函数只能通过网格和 token 定位；若内容超限，返回错误并建议拆页，不自动缩到阈值以下。
- Body 组件先以字号、字形宽度、可用宽度、行高和段后距确定性估算内容高度，再写入该高度并设置 `fit: resize`。布局报告记录 `measured_lines`、`measured_height`、`max_height` 和 `fit_mode`；短正文占据接近整个最大容器属于 QA 错误。

成熟开源 skill 普遍强调渲染闭环和溢出零容忍；模块化 CLI 项目则说明模板抽取、图表和构建脚本值得分离。[SC-25](source-catalog.md#sc-25) [SC-28](source-catalog.md#sc-28)

架构比较还保留两种相反但有价值的参照：Presentation-Slides 把内容判断层与稳定生成引擎分开，[SC-26](source-catalog.md#sc-26) `slide-skill` 则展示了几乎无依赖的纯判断型方案。[SC-27](source-catalog.md#sc-27) 本项目因要求可编辑 PPTX、裁图、引用追溯和自动 QA，选择前者的分层思路，但仍让 `SKILL.md` 保持轻量。

## 素材、裁图与引用

### `assets-manifest.json`

每个素材记录：

```json
{
  "asset_id": "paper1-fig3b",
  "source": "inputs/paper.pdf",
  "source_locator": {"page": 7, "figure": "3b"},
  "operation": ["render@300dpi", "crop:120,220,1450,980"],
  "license": "article figure; presentation use to be confirmed",
  "scientific_integrity": {"axes_kept": true, "legend_kept": true}
}
```

### 引用解析

优先从 DOI、Crossref 元数据或 PDF 元数据获取；无法确认时保留原字符串并标 `unverified`，不得猜补作者或期刊。幻灯片页脚显示短引，notes 和 `citations.json` 存完整引文与定位。

### Panel 裁切

自动算法只提出候选 bbox；最终必须检查坐标、图例、比例尺和 panel 标签。复杂图拆页的依据来自科学演示指南，而非任意视觉偏好。[SC-01](source-catalog.md#sc-01) [SC-10](source-catalog.md#sc-10)

## 既有幻灯片重设计

解析旧 deck 后，先生成不可变快照和语义映射：

```text
old slide 12 / object 7
  └─ claim C-18
     ├─ evidence paper.pdf p.7 fig.3b
     └─ new slides R-14, R-15
```

python-pptx 适合读取和修改常见对象，但复杂 OOXML、备注和嵌入对象存在能力边界，因此项目不承诺完全 round-trip。[SC-32](source-catalog.md#sc-32) 推荐默认“重建到新 PPTX”，保留原文件，并把所有删除、移动、拆分和裁切写入 `redesign-log.md`；不允许重绘视觉内容。

## 质量保证

### 静态检查

`qa-layout`：越界、对象碰撞、最小字号、安全边距、空占位符、非唯一标题。

`qa-accessibility`：对比度、阅读顺序、alt text、仅颜色编码、语言标记。阈值使用 WCAG 4.5:1/3:1 和 Microsoft PowerPoint 无障碍要求。[SC-06](source-catalog.md#sc-06) [SC-07](source-catalog.md#sc-07)

`qa-science`：缺单位/图例/样本量/误差定义、裁掉比例尺、比较 panel 尺度不一致且未标、声明与来源不一致、推断未标记、引用缺失、未经裁切的整页截图、未披露生成图或任何其他视觉来源。

`qa-timing`：备注秒数求和、段落比例、关键结果出现时间、超时风险。

### 视觉检查

1. 生成 4×N contact sheet，检查节奏、重复和视觉层级。
2. 单页 100% 检查标题换行、中文字体、线宽、裁图和 citation。
3. PDF 与 PPTX 页数、标题和图像哈希对比。
4. 至少在一种替代字体环境或目标演示机器复验。

### 失败策略

自动修复只允许无语义风险的文字和图像几何调整。涉及删字、换图、改结论、来源不确定或违反视觉来源白名单时，输出 `needs-review`，并保留可用的中间产物。QA 未通过时不得把 deck 标为 final。

## 评测体系

### 测评集

为七类场景各建立至少 3 个公开或可再分发样本：生命科学、计算/工程、社科或临床各有覆盖；包含短/长、中文/英文、干净/复杂输入。公开示例可从 Stanford Journal Club 模板、Andrews 多学科答辩样例、SERC 组会 rubric、Columbia talk archive、UNH 答辩记录中抽样，但只使用许可允许的部分。[SC-10](source-catalog.md#sc-10) [SC-37](source-catalog.md#sc-37) [SC-38](source-catalog.md#sc-38) [SC-39](source-catalog.md#sc-39) [SC-40](source-catalog.md#sc-40)

### 四层指标

| 层 | 指标 | 判定方式 |
|---|---|---|
| 科学忠实 | 主张可追溯、数值/单位/不确定性/限定词一致、无伪造 | 来源抽查 + 规则 |
| 叙事质量 | 场景匹配、每页一个主要交流目标、关键结果及时出现、结尾闭环 | 双盲专家 rubric |
| 视觉可用 | 溢出、字号、对比度、裁图、层级、节奏、比较成本 | 自动检查 + montage 盲评 |
| 工程稳健 | 可重复构建、跨平台渲染、notes/引用完整、失败可诊断 | CI 与回归测试 |

### Rubric（每项 1–5）

`audience fit`、`story coherence`、`evidence selection`、`scientific integrity`、`visual hierarchy`、`graphical comparison`、`uncertainty communication`、`readability`、`citation completeness`、`timing`、`actionable ending`。另设硬失败：伪造数据、错配来源、裁掉关键轴/比例尺、隐藏不确定性、主讲页越界、文件无法打开。

### 对照与回归

- 与“直接按论文目录生成”和“原 PPT 仅换主题”两个弱基线比较。
- 同一输入至少生成两次，评估科学事实一致性和布局稳定性。
- 每个组件保留 golden render；主题或渲染器升级后做像素差和语义差。
- 对提示或工作流做小改动后重跑代表性评测，符合 OpenAI 官方模型指南的迭代建议。[SC-35](source-catalog.md#sc-35)
- 可用 Python/string grader 检查格式和硬规则，用模型 grader 辅助叙事评分，但最终发布需人工盲评；官方 API 支持组合多类 grader。[SC-36](source-catalog.md#sc-36)

### 发布门槛（项目决定）

- 100% 文件可打开；0 个越界/溢出硬错误。
- 100% 外部图和数据页有来源；随机主张追溯准确率 100%。
- 正文/背景对比度 100% 达标；仅颜色编码错误为 0。
- 场景 rubric 平均 ≥4.0/5，且 `scientific integrity` 单项不得低于 4。
- 目标时长演练中位数在 `-10% 至 +5%` 内。

## Git、CI 与发布

### 分支与提交

使用短分支和 Conventional Commits：`feat: add paper-presentation router`、`fix: preserve scale bars during crop`、`docs: cite accessibility thresholds`。每次规范变更必须带来源或标明“项目决定”；每个组件变更带 golden render。

### CI

建议 GitHub Actions 矩阵：

1. Python/Node 依赖与 schema 校验。
2. 单元测试：裁切、引用、颜色对比、几何。
3. fixture 端到端生成。
4. PPTX ZIP/OOXML 完整性和 notes 检查。
5. 渲染后截图差异；渲染后端不可用时不得伪装通过。
6. 许可证与秘密扫描；产物不得包含输入绝对路径。

### 版本

采用 SemVer。主题 token 或文档新增为 minor；中间 schema 不兼容为 major；bugfix 不改变输出合同。发布包包含 skill 目录、变更日志、eval 摘要和已知限制。OpenAI API 支持从目录或 ZIP 创建并管理 skill 版本。[SC-30](source-catalog.md#sc-30)

## 安全与科研诚信

- 默认只在工作区处理未发表数据；不自动上传外部服务。
- 日志只存哈希和相对路径，不写 API key、患者标识或完整敏感文本。
- OCR、图像生成、外部检索和数据近似必须进入 provenance。
- 发现 PII/PHI、保密标记或许可不清的素材时停止外发和公开样例打包。
- AI 参与生成须在 `qa-report` 记录模型、版本、时间、输入类别和人工复核者；引用真实性不能由模型自证。

## 里程碑与完成定义

### M0：规范与评测基线

完成三份指南、来源目录、主题 token、七类 rubric、10–15 个许可清晰的最小 fixture。

### M1：Paper Presentation MVP

实现 PDF ingest、evidence map、figure crop、4 种 body layout、speaker notes、PPTX/PDF/PNG、静态 QA；通过至少 3 篇不同学科论文。

### M2：Update / Conference / Literature

加入时间路由、状态标签、证据矩阵和文献集合引用；完成三类人工盲评。

### M3：Defense / Proposal

加入贡献地图、aim/risk/milestone 组件和结构化 backup。

### M4：Redesign

实现 PPTX 审计、对象映射、change log 和非破坏重建；覆盖复杂对象降级策略。

### 完成定义

一个场景只有在“文档规则、schema、组件、fixture、自动检查、人工 rubric、可复现示例”全部存在时才算支持；仅有 prompt 或模板不算完成。

## 引用来源

本规范使用 [SC-01](source-catalog.md#sc-01)、[SC-06](source-catalog.md#sc-06)、[SC-07](source-catalog.md#sc-07)、[SC-10](source-catalog.md#sc-10)、[SC-25](source-catalog.md#sc-25)、[SC-28](source-catalog.md#sc-28)–[SC-40](source-catalog.md#sc-40)、[SC-41](source-catalog.md#sc-41)、[SC-46](source-catalog.md#sc-46) 与 [SC-47](source-catalog.md#sc-47)。完整元数据、链接、证据角色和 `evidence_type` 见 [source-catalog.md](source-catalog.md)。
