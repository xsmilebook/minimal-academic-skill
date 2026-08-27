# 科研幻灯片调研：来源目录与检索说明

本目录是本项目三份设计指南的统一证据索引。指南中的 `[SC-xx]` 均链接到这里；访问日期均为 **2026-08-27**。来源的内容被转述而非长段引用。

## 目录

- [检索方法](#检索方法)
- [证据等级](#证据等级)
- [视觉与认知原则](#视觉与认知原则)
- [七类报告方法](#七类报告方法)
- [Skill 与生成工具](#skill-与生成工具)
- [模范样例与测评语料](#模范样例与测评语料)
- [局限](#局限)

## 检索方法

本次采用目的导向的范围综述（scoping review），而非可用于效应量合并的系统综述。检索组合覆盖：`scientific presentation slide design`、`assertion evidence slides`、`journal club presentation guide`、`research in progress presentation`、`thesis defense presentation`、`research proposal presentation`、`10 minute conference talk`、`literature review presentation`、`PowerPoint accessibility`、`presentation skill GitHub`、`PptxGenJS speaker notes`。优先顺序为同行评审研究、标准/官方文档、大学或会议指南、开源项目一手文档、公开样例。

纳入标准：来源必须能支持具体设计决策、场景结构、实现能力或评测标准；可定位到稳定 URL；与科研口头汇报直接相关。排除：无作者或出处的营销博客、只展示模板而不说明用途的素材站、无法核验的二手摘要。GitHub 项目只用于提取工程模式，不作为认知效果证据。

## 证据等级

- **A**：同行评审论文、标准、软件官方文档或官方 API；用于核心原则和能力边界。
- **B**：大学、研究机构、学术会议的正式指南；用于场景流程和可操作建议。
- **C**：开源项目一手文档或公开演示样例；用于工程模式、版式语料和启发，不推断因果效果。

## 视觉与认知原则

### SC-01

**A｜Naegle, K. M. (2021). “Ten simple rules for effective presentation slides.” PLOS Computational Biology, 17(12), e1009554.** 直接支持一页一意、结论式标题、删减非必要信息、复杂多面板图拆页、字号与对比度、逐页引用、演练和备用 PDF。DOI: 10.1371/journal.pcbi.1009554. [全文](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)

### SC-02

**A｜Lortie, C. J. (2017). “Ten simple rules for short and swift presentations.” PLOS Computational Biology, 13(3), e1005373.** 支持短报告聚焦一个总信息、每页一个主点、图优于表、先展示图再解释，以及严格计时。DOI: 10.1371/journal.pcbi.1005373. [全文](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005373)

### SC-03

**A｜Root Kustritz, M. V. (2014). “Effect of differing PowerPoint slide design on multiple-choice test scores for assessment of knowledge and retention in a theriogenology course.” Journal of Veterinary Medical Education, 41(3), 311–317.** 对比传统与 assertion–evidence 幻灯片；研究中两组短期测验接近，但 assertion–evidence 组的延迟保持更好。用于支持该结构值得作为默认候选，不外推为所有场景的唯一最优方案。DOI: 10.3138/jvme.0114-004R. [PubMed 记录](https://pubmed.ncbi.nlm.nih.gov/25000882/)

### SC-41

**A｜Garner, J. K., & Alley, M. P. (2013). “How the design of presentation slides affects audience comprehension: A case for the assertion-evidence approach.” International Journal of Engineering Education, 29(6), 1564–1579.** 在 110 名工程学生中比较整合与违背六项多媒体学习原则的技术演示；用于支持 assertion–evidence 与理解、错误概念和延迟回忆的关系，同时保留其教育情境限制。[Penn State 书目与摘要](https://pure.psu.edu/en/publications/how-the-design-of-presentation-slides-affects-audience-comprehens/) · [论文 PDF](https://writing.engr.psu.edu/ae_comprehension.pdf)

### SC-04

**A｜Mutlu-Bayraktar, D., Cosgun, V., & Altan, T. (2019). “Cognitive load in multimedia learning environments: A systematic review.” Computers & Education, 141, 103618.** 用于建立减少无关负荷、协调文本与视觉的认知依据。DOI: 10.1016/j.compedu.2019.103618. [出版页](https://www.sciencedirect.com/science/article/pii/S036013151930171X)

### SC-05

**A｜Wong, B. (2011). “Color blindness.” Nature Methods, 8, 441.** 用于颜色可辨识性和避免只靠红绿编码。DOI: 10.1038/nmeth.1618. [DOI 页面](https://doi.org/10.1038/nmeth.1618)

### SC-06

**A｜Microsoft Support. “Make your PowerPoint presentations accessible to people with disabilities.”** 支持唯一标题、逻辑阅读顺序、足够对比度、颜色不能作为唯一信号、无衬线字体和留白。[官方指南](https://support.microsoft.com/en-gb/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25)

### SC-07

**A｜W3C. “Understanding Success Criterion 1.4.3: Contrast (Minimum), WCAG 2.2.”** 正常文本最低 4.5:1，大文本最低 3:1；用于机器化对比度检查。[标准说明](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum)

### SC-08

**B｜University of Arizona, Disability Resource Center. “PowerPoint Accessibility.”** 建议标题约 32 pt、正文至少 24 pt，并说明字体、对比度、替代文本和阅读顺序。[机构指南](https://accessibility.arizona.edu/documents-media/powerpoint)

### SC-09

**A｜Microsoft Support. “Change the size of your PowerPoint slides.”** 确认 PowerPoint 宽屏默认比例为 16:9，宽屏尺寸为 13.333 × 7.5 英寸。[官方说明](https://support.microsoft.com/en-us/office/change-the-size-of-your-powerpoint-slides-040a811c-be43-40b9-8d04-0de5ed79987e)

## 七类报告方法

### SC-10

**B｜Stanford Biomedical Data Science. “Journal Club Presentation Template.”** 25 页可编辑结构，覆盖选文理由、问题、背景、目标、方法、结果、方法评价、结论、个人评议与总结；明确建议从复杂图中提取局部。[PDF](https://dbds.stanford.edu/wp-content/uploads/2023/06/journal-club-template.pdf)

### SC-11

**B｜University of Florida, Molecular Genetics & Microbiology. “Journal Club Presentation Tips.”** 支持白底、放大图表、少文本，以及按假设—设计—数据—解释—新问题解读每幅结果图。[PDF](https://mgm.ufl.edu/files/2014/09/Journal-club-presentation-tips.pdf)

### SC-12

**B｜UCSF Tetrad Program. “Research in Progress Instructions.”** 给出 3、8、12、20 分钟报告的典型页数预算，并强调演练。[网页](https://tetrad.ucsf.edu/events/ResearchinProgressInstructions)

### SC-13

**B｜University of Colorado Anschutz. “Work in Progress Presentation Instructions and What to Include.”** 支持按研究空白、目标/方法、已完成工作、路障、结果意义与下一步展开。[PDF](https://medschool.cuanschutz.edu/docs/librariesprovider31/academy-of-medical-educators/wip-presentation-instructions-and-what-to-include-20.pdf?sfvrsn=4b5280b9_2)

### SC-14

**B｜Children’s Hospital of Philadelphia Research Institute. “Works in Progress Session Presentation Guidelines.”** 强调根据项目成熟度调整内容，并清楚提出希望听众反馈的问题。[PDF](https://www.research.chop.edu/sites/default/files/web/sites/default/files/pdfs/WorksInProgress_SessionPresentationGuidelines.pdf)

### SC-15

**B｜Naval Postgraduate School. “A Suggested Outline for a PhD Thesis Defense.”** 以原创主张及验证为核心，给出问题、重要性、贡献、相关工作、验证、结果、影响的答辩结构。[网页](https://faculty.nps.edu/ncrowe/phd_defense_outline.htm)

### SC-16

**B｜University of Utah, College of Social Work. “Suggested Outline for Thesis/Dissertation Defense Presentation.”** 建议 30–40 分钟，不复述整篇论文，而是展示主要模式、结论与意义。[网页](https://socwk.utah.edu/phd/handbook-and-resources/suggested-defense.php)

### SC-17

**B｜MIT. “Thesis Defense.”** 以背景—问题—方法—结果—结论为紧凑骨架，并强调让非细分方向的听众理解研究意义。[网页](https://web.mit.edu/21.guide/th-defen.htm)

### SC-18

**B｜St. Lawrence University Libraries. “Presenting Your Research Proposal.”** 将方案汇报定位为对问题和方法的公开检验，要求说明已有知识、工作假设、方法与需要的反馈。[网页](https://library.stlawu.edu/guide/presenting-your-research)

### SC-19

**B｜MIT OpenCourseWare. “Lecture 3.2: Research proposal presentations.”** 生物工程课程的方案汇报教学材料，用于校核提案结构和现场说服任务。[课程资源](https://ocw.mit.edu/courses/20-109-laboratory-fundamentals-in-biological-engineering-fall-2007/resources/lec3_2_atissa/)

### SC-20

**B｜Pacific Symposium on Biocomputing. “Top 10 Suggestions for a Good Oral Presentation.”** 针对 10 分钟学术报告，强调只保留相关视觉、浅底深字、大字号、图优于表、突出意义并照顾跨领域听众。[PDF](https://psb.stanford.edu/previous/psb21/conference-materials/top10.pdf)

### SC-21

**B｜University of California, Merced, Physics. “Guidelines for a 10-minute scientific talk.”** 支持尽早提出问题、压缩方法、把时间集中到结果与意义。[PDF](https://physics.ucmerced.edu/sites/physics.ucmerced.edu/files/page/documents/talk_guidelines.pdf)

### SC-22

**B｜Georgia State University. “Literature Review Presentation.”** 明确要求按比较、冲突、改进与开放问题综合，而非逐篇论文串讲，并要求为来源和图像署名。[网页](https://hallertau.cs.gsu.edu/~mweeks/lit_review_pres_only.html)

### SC-23

**B｜Texas A&M University Writing Center. “Literature Review Move Analysis.”** 用于把综述组织为研究领域、关系与空白的论证移动；资源许可为 CC BY-NC 3.0。[教学资源](https://oaktrust.library.tamu.edu/items/8b920374-0241-4f20-8e6f-bcd68f83a5b8)

### SC-24

**B｜University of Central Florida Pressbooks. “Writing the Literature Review.”** 支持综述必须形成论点和综合框架，而不是独立摘要的堆叠。[开放教材](https://pressbooks.online.ucf.edu/strategies2e/chapter/writing-the-literature-review/)

## Skill 与生成工具

### SC-25

**C｜Anthropic. `skills/skills/pptx/SKILL.md`.** 开源演示文稿 skill 的一手规范；可借鉴视觉约束、渲染—检查—修复闭环和溢出零容忍。[GitHub](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md)

### SC-26

**C｜HubertHua. `Presentation-Slides/SKILL.md`.** 展示“内容判断层”和稳定生成引擎分离、确定性 QA 的工程模式。[GitHub](https://github.com/HubertHua/Presentation-Slides/blob/main/SKILL.md)

### SC-27

**C｜hunkim. `slide-skill`.** 轻量、少依赖的判断型 slide skill；用于比较极简 Skill 与完整工具链的边界。[GitHub](https://github.com/hunkim/slide-skill)

### SC-28

**C｜jiandong. `pptx-skills`.** 展示模板抽取、图表和构建脚本模块化的 CLI 组织方式。[GitHub](https://github.com/jiandong01/pptx-skills)

### SC-29

**A｜OpenAI Codex built-in Skill Creator specification.** 本机文件 `C:\Users\dell\.codex\skills\.system\skill-creator\SKILL.md`；规定 skill 的渐进披露、`SKILL.md` 前置元数据、`scripts/`、`references/`、`assets/` 分工以及创建/验证流程。该条是安装环境的一手规范，不是公开网页。

### SC-30

**A｜OpenAI Developers. “Skills: create.”** 说明 Skill 可作为目录或 ZIP 上传并进行版本化。[官方 API 参考](https://developers.openai.com/api/reference/python/resources/skills/methods/create)

### SC-31

**A｜PptxGenJS. “Speaker Notes.”** 说明通过 `slide.addNotes()` 写入备注，并给出分段文本示例。[官方文档](https://gitbrent.github.io/PptxGenJS/docs/speaker-notes.html)

### SC-32

**A｜python-pptx documentation. “Presentations.”** 说明可创建和修改 `.pptx`；用于定义解析既有幻灯片和 OOXML 保真边界。[官方文档](https://python-pptx.readthedocs.io/en/stable/user/presentations.html)

### SC-33

**A｜PyMuPDF documentation. “The Basics.”** 支持 PDF 文本、图像、页面渲染与 OCR 工作流，用于论文输入解析和 panel 裁切。[官方文档](https://pymupdf.readthedocs.io/en/latest/the-basics.html)

### SC-34

**A｜The Document Foundation. “LibreOffice Impress Guide.”** 用作可选的无界面 PPTX→PDF 转换与兼容性验证依据。[PDF](https://documentation.libreoffice.org/assets/Uploads/Documentation/en/IG70/IG70-ImpressGuide.pdf)

### SC-35

**A｜OpenAI Developers. “Using GPT-5.4 / latest model guidance.”** 支持保持提示指令精简、避免重复，并在小改动后重跑代表性评测。[官方指南](https://developers.openai.com/api/docs/guides/latest-model)

### SC-36

**A｜OpenAI API Reference. “Grader models.”** 说明可组合模型、Python、字符串、标签和相似度 grader；用于自动与人工混合测评设计。[官方参考](https://developers.openai.com/api/reference/ruby/resources/graders/subresources/grader_models)

## 模范样例与测评语料

### SC-37

**C｜Andrews University Honors. “Thesis Presentation Slideshows.”** 多学科答辩样例集合，页面注明经作者许可展示；适合测试领域迁移，不等同于质量金标准。[样例库](https://www.andrews.edu/services/honors/research/thesis-presentation-slideshows.html)

### SC-38

**C｜SERC/Carleton College. “Group meeting guidelines and rubric.”** 公开的组会规范与评分表，许可为 CC BY-NC-SA 3.0；适合构建 Research Update 人工 rubric。[资源页](https://serc.carleton.edu/details/files/458306.html)

### SC-39

**C｜Dan Ellis, Columbia University. “Talks.”** 真实学术演讲档案，可用于会议报告的叙事密度和视觉节奏抽样，不直接复制素材。[样例库](https://www.ee.columbia.edu/~dpwe/talks/)

### SC-40

**C｜University of New Hampshire Scholars’ Repository. “Thesis defense presentation” (example record).** 机构库中的答辩演示样例，用于验证长篇论文向口头报告压缩的方式。[记录页](https://scholars.unh.edu/thesis/1411/)

## 局限

本次检索未穷尽所有学科、语言和无障碍标准，也未对每项版式参数做因果实验。来源中的字号、页数和时间预算多为经验阈值，必须服从场地、屏幕、院系规定和听众距离。公开样例存在幸存者偏差；项目只提取结构与质量维度，不把单个样例的风格当作默认模板。后续版本应记录检索式、候选数量、纳入/排除理由，并引入中文报告与不同 STEM/社科领域的盲评样本。
