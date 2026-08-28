# 科研极简风：视觉与信息设计规范

本规范把“极简”定义为：**用最少的视觉竞争，让听众在演讲节奏内识别主张、证据和不确定性**。它不等于空白很多、只有黑白，也不允许以简洁为由删除科学限定、统计信息或来源。

本项目定位为：**an evidence-informed system for clear, minimal, scientifically faithful academic presentations**。标注为 `P`（项目约定）的数值是可测试、可配置的默认值，并非文献证明的唯一最优值；若院系模板、场地或无障碍要求更严格，以后者为准。

## 目录

- [设计原则](#设计原则)
- [五层理论基础](#五层理论基础)
- [Evidence-backed principles 与项目约定](#evidence-backed-principles-与项目约定)
- [主题令牌](#主题令牌)
- [版式系统](#版式系统)
- [标题与文字](#标题与文字)
- [科学图表沟通](#科学图表沟通)
- [图表、表格与公式](#图表表格与公式)
- [颜色与无障碍](#颜色与无障碍)
- [引用与来源](#引用与来源)
- [动效、逐步揭示与讲者备注](#动效逐步揭示与讲者备注)
- [逐页 QA](#逐页-qa)
- [引用来源](#引用来源)

## 设计原则

### 1. 一页只有一个主要交流目标

一页应让听众完成一个主要问题、主张、比较、机制理解或决策，而不是机械要求“一页一图”。两个对照 panel、多个共享尺度的 plots 或一组机制节点可以同页，只要它们共同服务一个可复述的 scientific message。若一页包含两个彼此独立的结论或需要多次改变阅读任务，默认拆页。[SC-01](source-catalog.md#sc-01) [SC-03](source-catalog.md#sc-03) [SC-41](source-catalog.md#sc-41)

### 2. 一个 dominant evidence structure

Evidence slide 应有一个主导证据结构，它可以是单幅主图、左右比较、共享结论的一组 plots、pipeline 或 mechanism diagram。次要元素只用于定位、比较或解释。复杂多面板图优先裁出关键 panel，必要时拆页，不把整幅图缩成邮票。[SC-01](source-catalog.md#sc-01) [SC-11](source-catalog.md#sc-11) 主结构占可用面积 55–75% 仅是 `P` 级布局启发式，不是证据支持的最优区间。

### 3. 极简是删减无关负荷，不是删减证据

多媒体学习研究支持控制超出任务需要的加工、分段复杂内容并用 signaling 引导注意；在本项目中，对应为删除装饰、重复句和不服务主张的对象，同时保留坐标、单位、误差、样本量、显著性和关键限定词。[SC-42](source-catalog.md#sc-42) [SC-04](source-catalog.md#sc-04) 医学课堂的对照研究说明这些原则可迁移到真实 lecture，但不能据此推出任意学科和版式参数都具有相同效果。[SC-44](source-catalog.md#sc-44) [SC-45](source-catalog.md#sc-45)

### 4. 幻灯片与讲述互补

幻灯片呈现能被看见和比较的结构；讲者说明因果链、方法选择、限制和转场。正文不是逐字稿。短报告指南也建议让视觉补充口头表达，而非重复整段讲话。[SC-02](source-catalog.md#sc-02) [SC-20](source-catalog.md#sc-20)

### 5. 科学诚信优先于视觉一致

来源图的实验组颜色可以保留，以避免语义漂移；主题强调色只用于标题下划线、焦点框、进度和 skill 新增标注。不得为了统一配色而改变热图、显微通道、置信区间或组别编码。

## 五层理论基础

1. **Cognitive processing**：工作记忆容量、双通道、coherence、signaling、redundancy 和 segmenting；用于决定删什么、分几步讲、文字与讲述如何互补。[SC-42](source-catalog.md#sc-42) [SC-04](source-catalog.md#sc-04)
2. **Visual perception**：discriminability、分组、注意、比较成本和 graphical perception；用于决定视觉编码、共同比较轴和阅读路径。[SC-43](source-catalog.md#sc-43) [SC-46](source-catalog.md#sc-46) [SC-47](source-catalog.md#sc-47)
3. **Scientific evidence presentation**：assertion headline、视觉证据和真实课堂中的理解/保持；用于 evidence slide 的信息架构，并保留研究情境限制。[SC-03](source-catalog.md#sc-03) [SC-41](source-catalog.md#sc-41) [SC-44](source-catalog.md#sc-44) [SC-45](source-catalog.md#sc-45)
4. **Scientific visualization practice**：figure composition、layout、labels、color、uncertainty 和 storytelling；用于把感知研究转换为科研图操作。[SC-48](source-catalog.md#sc-48)–[SC-53](source-catalog.md#sc-53)
5. **Accessibility and implementation**：contrast、reading order、alt text、字体和 PowerPoint 交付边界；用于自动 QA。[SC-06](source-catalog.md#sc-06)–[SC-09](source-catalog.md#sc-09)

## Evidence-backed principles 与项目约定

| 类型 | 可以据此做什么 | 典型条目 |
|---|---|---|
| Evidence-backed | 降低无关负荷、用 signaling 引导注意、让文字与图互补、为证据页采用主张—证据结构、选择更利于比较的编码、保留不确定性与颜色冗余 | [SC-42](source-catalog.md#sc-42)、[SC-46](source-catalog.md#sc-46)、[SC-47](source-catalog.md#sc-47)、[SC-41](source-catalog.md#sc-41)、[SC-07](source-catalog.md#sc-07) |
| Project convention (`P`) | 保持产品视觉一致和生成器稳定；可随场地、用户模板或评测结果覆盖 | 16:9、白底、0.50 in 边距、12 列网格、精确字号、单一主题强调色、55–75% 主结构、字数 warning |

任何具体参数都必须能回答“这是外部证据、标准下限还是项目默认”。不得把字号、边距、网格列数、白底或单一 accent color 描述为普适科学结论。

## 主题令牌

以下是项目默认，可通过 `theme.yaml` 覆盖：

```yaml
canvas:
  ratio: "16:9"
  width_in: 13.333
  height_in: 7.5
colors:
  background: "#FFFFFF"
  text_primary: "#20242A"
  text_secondary: "#667085"
  text_muted: "#98A2B3"
  rule: "#D0D5DD"
  accent: "#2F6B5F"
  warning: "#B54708"
fonts:
  latin: ["Arial", "Helvetica", "Aptos", "Calibri"]
  cjk: ["Microsoft YaHei", "Noto Sans CJK SC", "Source Han Sans SC"]
sizes_pt:
  cover_title: 42
  body_title: 34
  body_default: 24
  body_minimum: 20
  figure_label_target: 16
  citation_provenance: 11
  citation_readable: 13
```

16:9 与 13.333 × 7.5 英寸遵循 PowerPoint 宽屏默认尺寸。[SC-09](source-catalog.md#sc-09) 白底、深色正文、灰色辅助信息和单一强调色均为 `P` 级产品定位，不是声称其他配色无效。实际可读性还要通过目标场地、屏幕、投影亮度和观看距离检查。

字体回退必须随生成环境检测。PPTX 中未嵌入字体时，交付前应在目标系统或替代字体环境渲染一次，避免中文换行漂移。

## 版式系统

### 安全区域与网格

`P` 级默认：四边安全边距 `0.50 in`；标题区高 `0.55–0.70 in`；引用区高 `0.22–0.32 in`；内容列间距 `0.28 in`。对象应对齐到 12 列网格或明确的视觉基线；网格、对齐和分组用于揭示层级，但具体列数和边距不是认知研究得出的最优值。[SC-49](source-catalog.md#sc-49)

### Body slide 的四种主布局

1. **Full visual**：标题 + 近全幅图；用于单一关键结果或示意图。
2. **Visual + interpretation**：65/35 或 70/30；大图配 1–3 条结论/限制。
3. **Comparison**：左右等宽或 60/40；必须有共同比较轴和明确结论。
4. **Process/model**：中心流程或机制图；每一步只保留必要标签。

版式的选择由信息关系决定，不能为“版面多样”随机轮换。标题、图例、引用和页码保持稳定位置；主视觉可以变化。

### 空白的用途

空白用于分组、建立层级和保护阅读路径。不得通过把对象缩小来“制造空白”。若主视觉占用不足，先检查是否应该放大证据、删去第二焦点或改为居中单栏。

## 标题与文字

### 字号

- Body slide 标题：**32–36 pt** 优先，默认 34 pt；28–30 pt 只在长标题且无法更简洁时使用，最多两行。
- 正文：**22–24 pt** 优先，默认 24 pt；20 pt 仅用于 secondary content；`<20 pt` 触发 warning。
- 图内关键标签：目标不低于 16 pt；原论文图太小则优先裁切、放大或补标。
- Citation：仅供 provenance 时 11–12 pt；若希望现场阅读，则目标 12–14 pt，默认 13 pt。

University of Arizona 的机构指南建议约 32 pt 标题、至少 24 pt 正文；Microsoft 也建议使用较大的无衬线字体和足够留白。[SC-08](source-catalog.md#sc-08) [SC-06](source-catalog.md#sc-06) 这些仍是通用指导而非对所有会场的保证，因此生成器要把 `<20 pt` 作为警告，并在实际投影条件下复验。

### 标题语法

Evidence-bearing slide 优先：`Blocking X restores Y under hypoxia`。

避免：`Results`、`Experiment 2`、`Discussion`。结论式标题能让临时分心的听众重新进入论证，也便于仅浏览标题时还原故事。[SC-01](source-catalog.md#sc-01) 但 assertion–evidence 只作为**承载证据的结果、比较、机制结论、讨论主张和总结页**的默认结构。Section divider、agenda、timeline、definition、question framing、method overview 和 backup 可以使用问题式或描述式标题，例如 `How personalized networks were estimated`。

### 正文预算

- 每页正文通常不超过 40–60 个英文词或 60–90 个汉字；这是 `P` 级 warning 阈值，不是硬性认知上限。
- Bullet 只用于 enumeration、parallel items、checklist、criteria 和简洁 limitations；通常 2–4 条，每条一行左右。
- 科学论证默认使用 `claim → evidence → minimal interpretation`，不把“做了什么—分析什么—发现什么—可能重要”改写成连续 bullet。
- 不使用全大写长标题；不靠粗体覆盖整段。
- 加粗只标记句中结论词；强调色每页通常不超过 1–2 个局部。

Bullet 是并列信息的辅助表示，不是 scientific argument 的默认结构。医学课堂研究中被改造的传统材料正是以 bullet-heavy slides 为主要对照，但该研究比较的是一组多媒体设计改变，不能把效果完全归因于“去 bullet”单一操作。[SC-44](source-catalog.md#sc-44) [SC-45](source-catalog.md#sc-45)

### 中英文混排

中文优先 Microsoft YaHei / Noto Sans CJK / 思源黑体类中性无衬线字体；英文和数字可使用同族或 Arial/Aptos。避免中文正文使用斜体；物种名、变量和统计符号按学科规则处理。数字与单位间是否留空格遵循 SI/领域规范，整套 deck 保持一致。

## 科学图表沟通

科学图不是装饰素材，而是听众需要解码的证据系统。设计目标是降低定位、比较和解释的成本，同时保留足以检查结论的数据语义。[SC-46](source-catalog.md#sc-46) [SC-47](source-catalog.md#sc-47) Nature Methods 的实践文章进一步把编码、布局、标签、不确定性和叙事转化为科研图操作。[SC-48](source-catalog.md#sc-48)–[SC-52](source-catalog.md#sc-52)

### Panel 裁切与拆分

对每幅候选 Figure 执行：

1. 写出该页的主要问题、主张或比较任务。
2. 标出直接服务该任务的 panel、轴、图例、对照和统计信息。
3. 裁切时保留解释所需上下文；记录原图号、panel 字母、页码和 bbox。
4. 原图标签过小时优先放大或补标；补标是 presentation overlay，不覆盖数据。
5. 用最少的框、箭头或半透明遮罩建立 reading path，并保持原图可辨认。
6. 当一页需要先学编码、再比较多个条件、再解释机制时，拆成连续 build slides；保持相同裁切和尺度，避免听众重新定位。

允许多个 panel 同页的条件是：它们共同回答一个比较/机制问题，且能共享标题、尺度或图例。拆分多 panel 并逐步解释来自科研 slide 指南；Stanford 模板也建议抽取复杂图的必要部分。[SC-01](source-catalog.md#sc-01) [SC-10](source-catalog.md#sc-10)

### 比较与视觉编码

- 需要精确比较时，优先把数值编码到共同基线上的 position 或 length；慎用 angle、area、volume 和 3D。Cleveland 与 McGill 的实验为这种任务排序提供基础，但具体图型仍取决于数据和听众任务。[SC-46](source-catalog.md#sc-46)
- 比较多个 panel 时使用共同尺度、共同方向和一致排序；若科学原因要求不同尺度，必须就地标记，不能让相似外观暗示相同幅度。
- 类别较多时使用 direct labeling 或把标签靠近数据；避免听众在图例和数据之间反复切换。[SC-52](source-catalog.md#sc-52)
- 一张表只在需要查精确值时保留；若任务是比较模式、趋势或差异，优先转换为位置/长度编码清晰的图。
- 选择图型前写出 audience task：`locate`、`compare`、`rank`、`estimate`、`see distribution`、`trace path`。同一数据不应只按源论文图型机械复制。

### 不确定性与完整性

裁切或重绘后必须保留或重建：坐标与单位、组别、样本量/重复、误差定义、置信区间或分布、显著性说明、比例尺、方向和关键图例。不确定性是结果的一部分，不能因极简化隐藏。[SC-47](source-catalog.md#sc-47) [SC-51](source-catalog.md#sc-51)

如果误差条含义不明、统计单位与展示单位不一致或 panel 不能独立解释，标记 `NEEDS_SOURCE_REVIEW`。若来源像素不足，使用 `LOW_RES_SOURCE`；不能用生成式图像“补清晰”科学数据。

### 重绘条件

- **可以重绘**：拥有原始数值或可核验表格；能复现尺度、组别、误差和统计定义；重绘能明显改善投影可读性。
- **只裁切/补标**：只有位图、复杂显微图/解剖图、空间图谱、经过特定归一化的热图或无法完整复现的复合图。
- **必须停止确认**：数据只能估读、颜色语义不明、坐标被截断、原图许可不清或重绘可能改变科学解释。

所有重绘在 citation 中写 `redrawn from`，裁切写 `cropped from`，并在 `assets-manifest.json` 保留数据或 bbox 来源。

### 常见复杂图

- **Scatter plot**：保留原始点；必要时突出目标子集但不遮蔽总体分布；回归线同时显示不确定性和 `n`，不把相关描述改写成因果。
- **Heatmap**：说明色标、中心点、范围和聚类/排序方法；只在可比较时共享色标；为关键行列加直接标签，不用主题色替换科学 colormap。
- **Network**：先定义节点、边、方向和权重，再高亮一条 reading path；必要时依次显示局部子图与完整网络，避免一次解释所有节点。
- **Microscopy / imaging**：保留比例尺、通道、方向和处理说明；伪彩色、阈值或增强必须继承来源语义。
- **多组比较**：用一致排序、共同基线和 redundant encoding；减少 legend switching，避免只靠颜色区分。

### 示意图

机制图只表达作者或汇报者明确提出的模型。推断箭头与已验证箭头使用不同线型，并在图例说明；不依赖颜色作为唯一差别。[SC-05](source-catalog.md#sc-05) skill 新绘制的示意图需在备注中标为 `redrawn schematic`，并列出依据页。故事结构只能帮助组织证据，不能为获得更顺滑的叙事删除反例或不确定性。[SC-50](source-catalog.md#sc-50)

## 图表、表格与公式

### 图表

- 只在掌握原始数值或可核验表格时重绘；从位图估读必须标记为近似。
- 去除 3D、阴影、渐变、厚边框和无意义网格线。
- 坐标范围、零点、对数尺度与截断必须忠实；不可通过视觉比例夸大效应。
- 一页比较多个图时统一尺度；若不能统一，显式标记。
- 用直接标签替代远距离图例；误差和样本量不可因极简化消失。

### 表格

能用一句主张 + 两三个比较数字说清时，不放完整表。必须展示表时，保留 3–7 行关键记录、对齐小数、淡化非关键单元格并高亮一个读取路径。会议指南普遍建议在口头报告中优先图形而非密集表格。[SC-02](source-catalog.md#sc-02) [SC-20](source-catalog.md#sc-20)

### 公式

每页推进一个 equation family 或一个 mathematical reasoning step，而不是硬性限制公式数量。目标函数与其正则化形式、原式与一阶变换可以同页，只要听众只需完成一次明确推理。先说明变量和用途，再显示关系；长推导放 backup。公式应使用可编辑矢量/Office Math 或高分辨率 SVG，不能以模糊截图交付。

## 颜色与无障碍

### 对比度

生成器对文本与背景执行 WCAG 检查：正常文本至少 **4.5:1**，大文本至少 **3:1**。[SC-07](source-catalog.md#sc-07) 对科研报告，citation 虽小也必须满足正常文本阈值。

### 单一强调色

主题只定义一种主强调色；它用于 underline、导航、当前焦点、annotation 和 skill 新增的状态标记。数据编码颜色用于 group、condition、连续变量、statistical map、heatmap、anatomy 或 microscopy channel，不受单一主题色约束。Scientific semantics override theme consistency：不得替换原论文组别色、成像通道、正负效应或置信区间编码。两类颜色都必须考虑色盲，并辅以线型、形状、标签或纹理；颜色不能是唯一信息通道。[SC-05](source-catalog.md#sc-05) [SC-06](source-catalog.md#sc-06)

### 阅读顺序与替代文本

PPTX 对象顺序应与视觉阅读顺序一致；每页标题唯一；信息性图像提供简短 alt text，复杂图的详细解释放 speaker notes。Microsoft 将标题、阅读顺序、替代文本和颜色冗余列为 PowerPoint 无障碍要点。[SC-06](source-catalog.md#sc-06)

## 引用与来源

每张包含外部图、数据或非通识主张的页面都要在页脚就地引用。生成器内部保存完整引用，幻灯片显示压缩格式：

- 论文：`FirstAuthor et al., Journal, Year. DOI`
- 预印本：`FirstAuthor et al., Server, Year. DOI/URL (preprint)`
- 图像/网页：`Organization, title, year/date, short URL`
- 用户未发表数据：`Author/Lab, unpublished data, date`，需用户确认授权。

引用应在制作该页时立即加入，而不是最后统一补齐；格式需全 deck 一致。[SC-01](source-catalog.md#sc-01) 裁切 panel 时额外写 `Fig. 3b, cropped`；改绘写 `adapted/redrawn from`，不得让听众误以为是原图。

## 动效、逐步揭示与讲者备注

默认不用装饰性动效。确有顺序依赖时，优先用连续的静态 build slides，保证 PDF 备份也能表达完整逻辑。无必要的动画会增加故障和注意分散风险。[SC-01](source-catalog.md#sc-01)

### Pacing 是启发式，不是逐页配额

逐页目标时间用于规划和演练，不作为硬规则。概念或 transition 页可能只需数秒到 40 秒，简单结果约 30–60 秒，复杂证据页可能需要 1–3 分钟。拆页的依据是听众是否要在同一页完成多个相互独立的理解步骤，而不是是否超过固定 60 或 90 秒。整场报告仍以 rehearsal 为最终判据。[SC-01](source-catalog.md#sc-01) [SC-02](source-catalog.md#sc-02)

每页 speaker notes 固定包含：

```text
Intent: 听众离开本页时应知道什么
Orient: 先看哪里，编码是什么
Explain: 观察 → 解释 → 限制
Transition: 下一页为何出现
Timing: 目标秒数
Sources: 完整来源与素材定位
```

PptxGenJS 原生支持 `slide.addNotes()`，因此可编辑 PPTX 与备注作为一等输出，而不是额外文本文件。[SC-31](source-catalog.md#sc-31)

## 逐页 QA

### 自动检查

- 画布为 16:9，所有对象在安全区内。
- 不存在文字/形状越界、负坐标、重叠遮挡或空占位符。
- 标题唯一且不超过两行；正文 `<20 pt` 触发 warning；需现场阅读的 citation 目标不低于 12 pt。
- 文本对比度达标；颜色不是唯一编码。
- 图像有效分辨率达到目标显示尺寸；引用和 alt text 不缺失。
- `evidence_refs` 中的每个资源存在；裁切边界不去掉轴、图例或比例尺。
- 比较 panel 的尺度、方向和排序一致，或不同处已有就地标记；不确定性、`n` 和误差定义未被重绘丢失。
- 总备注时间不超过报告时长。

### 渲染检查

PPTX 必须先逐页渲染成 PNG 和 PDF，再做 montage 总览与 100% 单页检查。至少审查：信息层级、远距离可读性、图像裁切、字体替换、引用、跨页节奏和最后一页。渲染—检查—修复闭环是成熟开源 slide skill 的共同工程模式。[SC-25](source-catalog.md#sc-25)

### 人工科学检查

1. 只读标题能否复述故事？
2. 每页是否只有一个主要交流任务，且所有 panel 共同服务它？
3. 观察、解释和推断是否被区分？
4. 阴性结果、限制和不确定性是否被诚实保留？
5. 图与口头结论是否同尺度、同样本、同条件？
6. 随机抽取三条主张能否回到具体输入页或数据文件？

## 引用来源

本规范使用 [SC-01](source-catalog.md#sc-01)–[SC-11](source-catalog.md#sc-11)、[SC-20](source-catalog.md#sc-20)、[SC-25](source-catalog.md#sc-25)、[SC-31](source-catalog.md#sc-31) 以及 [SC-41](source-catalog.md#sc-41)–[SC-53](source-catalog.md#sc-53)。完整书目信息、证据角色、`evidence_type` 与局限见 [source-catalog.md](source-catalog.md)。
