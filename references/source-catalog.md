# 科研幻灯片调研：来源目录与检索说明

本目录是本项目三份设计指南的统一证据索引。指南中的 `[SC-xx]` 均链接到这里；访问日期均为 **2026-08-28**。来源的内容被转述而非长段引用。

## 目录

- [检索方法](#检索方法)
- [证据分类](#证据分类)
- [视觉与认知原则](#视觉与认知原则)
- [七类报告方法](#七类报告方法)
- [Skill 与生成工具](#skill-与生成工具)
- [模范样例与测评语料](#模范样例与测评语料)
- [局限](#局限)

## 检索方法

本次采用目的导向的范围综述（scoping review），而非可用于效应量合并的系统综述。检索组合覆盖：`scientific presentation slide design`、`assertion evidence slides`、`multimedia learning cognitive load`、`graphical perception`、`visual data communication`、`scientific figure design`、`journal club presentation guide`、`research in progress presentation`、`thesis defense presentation`、`research proposal presentation`、`10 minute conference talk`、`literature review presentation`、`PowerPoint accessibility`、`presentation skill GitHub`、`PptxGenJS speaker notes`。优先顺序为直接演示实验、可迁移的认知/感知研究、科研交流实践、标准/官方文档、大学或会议指南、开源项目一手文档和公开样例。

纳入标准：来源必须能支持具体设计决策、场景结构、实现能力或评测标准；可定位到稳定 URL；与科研口头汇报直接相关。排除：无作者或出处的营销博客、只展示模板而不说明用途的素材站、无法核验的二手摘要。GitHub 项目只用于提取工程模式，不作为认知效果证据。

## 证据分类

这里按**来源对本项目承担的证据角色**分类，而不是把不同问题的来源压成单一高低等级。每条来源标题前的第二个标签是 `evidence_type`。

- **E1 — Direct empirical evidence**：直接比较 slide、lecture 或 presentation 设计对理解、保持、迁移、误解或认知负荷的影响。
- **E2 — Transferable cognitive/perceptual science**：认知负荷、多媒体学习、视觉注意、工作记忆和 graphical perception 等可迁移研究。
- **E3 — Scientific communication practice**：科研交流论文、期刊专栏、大学/会议指南；用于把理论转化为实践，不单独证明因果效果。
- **E4 — Accessibility/technical standards**：无障碍标准、PowerPoint 官方规范和可机器检查的交付边界。
- **P — Project convention**：本项目为一致性和工程稳定性选定的可配置默认值；不是外部来源类别，也不伪装成因果证据。
- **R — Implementation reference**：工具官方文档与开源工程先例，只支持能力边界和架构选择。
- **X — Example/evaluation corpus**：公开样例或评分材料，只用于测试与启发，不能作为效果证据。

`evidence_type` 使用：`experiment`、`controlled_study`、`systematic_review`、`review`、`editorial`、`guideline`、`standard`、`technical_documentation`、`implementation_reference`、`example_corpus`。E1/E2 表示证据对设计问题的角色，不替代对样本、任务、偏倚和外推边界的逐项判断。

## 视觉与认知原则

### SC-01

**E3 · editorial｜Naegle, K. M. (2021). “Ten simple rules for effective presentation slides.” PLOS Computational Biology, 17(12), e1009554.** 支持每页聚焦一个主要交流目标、使用结论式标题、删减非必要信息、拆解复杂多面板图、保证字号与对比度、逐页引用、演练和准备备用 PDF。DOI: 10.1371/journal.pcbi.1009554. [全文](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)

### SC-02

**E3 · editorial｜Lortie, C. J. (2017). “Ten simple rules for short and swift presentations.” PLOS Computational Biology, 13(3), e1005373.** 支持短报告聚焦一个总信息、每页一个主点、图优于表、先展示图再解释，以及严格计时。DOI: 10.1371/journal.pcbi.1005373. [全文](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005373)

### SC-03

**E1 · controlled_study｜Root Kustritz, M. V. (2014). “Effect of differing PowerPoint slide design on multiple-choice test scores for assessment of knowledge and retention in a theriogenology course.” Journal of Veterinary Medical Education, 41(3), 311–317.** 对比传统与 assertion–evidence 幻灯片；研究中两组短期测验接近，但 assertion–evidence 组的延迟保持更好。用于支持该结构值得作为默认候选，不外推为所有场景的唯一最优方案。DOI: 10.3138/jvme.0114-004R. [PubMed 记录](https://pubmed.ncbi.nlm.nih.gov/25000882/)

### SC-41

**E1 · controlled_study｜Garner, J. K., & Alley, M. P. (2013). “How the design of presentation slides affects audience comprehension: A case for the assertion-evidence approach.” International Journal of Engineering Education, 29(6), 1564–1579.** 在 110 名工程学生中比较整合与违背六项多媒体学习原则的技术演示；用于支持 assertion–evidence 与理解、错误概念和延迟回忆的关系，同时保留其教育情境限制。[Penn State 书目与摘要](https://pure.psu.edu/en/publications/how-the-design-of-presentation-slides-affects-audience-comprehens/) · [论文 PDF](https://writing.engr.psu.edu/ae_comprehension.pdf)

### SC-04

**E2 · systematic_review｜Mutlu-Bayraktar, D., Cosgun, V., & Altan, T. (2019). “Cognitive load in multimedia learning environments: A systematic review.” Computers & Education, 141, 103618.** 用于建立减少无关负荷、协调文本与视觉的认知依据。DOI: 10.1016/j.compedu.2019.103618. [出版页](https://www.sciencedirect.com/science/article/pii/S036013151930171X)

### SC-05

**E3 · editorial｜Wong, B. (2011). “Color blindness.” Nature Methods, 8, 441.** 用于颜色可辨识性和避免只靠红绿编码。DOI: 10.1038/nmeth.1618. [DOI 页面](https://doi.org/10.1038/nmeth.1618)

### SC-42

**E2 · review｜Mayer, R. E., & Moreno, R. (2003). “Nine ways to reduce cognitive load in multimedia learning.” Educational Psychologist, 38(1), 43–52.** 提出双通道、容量有限和主动加工假设，并围绕 overload、segmenting、off-loading、signaling 和 redundancy 汇总理论与实验结果。它支持减少无关加工和分段呈现，但研究对象主要是多媒体学习材料，不能直接给出 PPT 的固定字号或版式。DOI: 10.1207/S15326985EP3801_6. [出版页](https://www.tandfonline.com/doi/abs/10.1207/S15326985EP3801_6)

### SC-43

**E2 · experiment｜Kosslyn, S. M., Kievit, R. A., Russell, A. G., & Shephard, J. M. (2012). “PowerPoint presentation flaws and failures: A psychological analysis.” Frontiers in Psychology, 3, 230.** 通过三个研究分析演示中对 discriminability、perceptual organization、limited capacity 和 informative change 等原则的违背；用于建立 presentation psychology 层，同时注意作者并未直接测量所有违例对学习结果的因果效应。DOI: 10.3389/fpsyg.2012.00230. [全文](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2012.00230/full)

### SC-44

**E1 · controlled_study｜Issa, N., Schuller, M., Santacaterina, S., Shapiro, M., Wang, E., Mayer, R. E., & DaRosa, D. A. (2011). “Applying multimedia design principles enhances learning in medical education.” Medical Education, 45(8), 818–826.** 在真实医学课程中比较传统与按多媒体原则改造的同内容讲座；改造组在短期保持和总分改善上更优，但作者明确指出迁移和长期学习仍需进一步验证。DOI: 10.1111/j.1365-2923.2011.03988.x. [PubMed](https://pubmed.ncbi.nlm.nih.gov/21752078/)

### SC-45

**E1 · controlled_study｜Issa, N., Mayer, R. E., Schuller, M., Wang, E., Shapiro, M. B., & DaRosa, D. A. (2013). “Teaching for understanding in medical classrooms using multimedia design principles.” Medical Education, 47(4), 388–396.** 在三年级医学生真实课堂中比较相同内容的传统 bullet slides 与多媒体原则改造版，并报告即时、1 周和 4 周保持/迁移结果；支持真实 lecture 场景的可迁移性，但样本来自单一院校和主题。DOI: 10.1111/medu.12127. [PubMed](https://pubmed.ncbi.nlm.nih.gov/23488758/) · [出版页](https://asmepublications.onlinelibrary.wiley.com/doi/full/10.1111/medu.12127)

### SC-46

**E2 · experiment｜Cleveland, W. S., & McGill, R. (1984). “Graphical perception: Theory, experimentation, and application to the development of graphical methods.” Journal of the American Statistical Association, 79(387), 531–554.** 建立 elementary perceptual tasks 并用实验比较定量判断精度；用于选择 position、length、angle 和 area 等编码及判断图表是否支持准确比较，而不是把其任务排序机械套到所有科学图。DOI: 10.1080/01621459.1984.10478080. [DOI 页面](https://doi.org/10.1080/01621459.1984.10478080)

### SC-47

**E2 · review｜Franconeri, S. L., Padilla, L. M., Shah, P., Zacks, J. M., & Hullman, J. (2021). “The science of visual data communication: What works.” Psychological Science in the Public Interest, 22(3), 110–161.** 综合 visual attention、working memory、comparison、conventions、uncertainty 和 audience literacy 研究；用于诊断图为何难读，以及指导焦点、比较和不确定性呈现。DOI: 10.1177/15291006211051956. [出版页](https://journals.sagepub.com/doi/abs/10.1177/15291006211051956)

### SC-48

**E3 · editorial｜Wong, B. (2010). “Design of data figures.” Nature Methods, 7, 665.** 将科学图视为作者编码、读者解码的交流系统，并把 graphical perception 引入生命科学 figure 设计；用于科研图构成和编码选择的实践转换。DOI: 10.1038/nmeth0910-665. [出版页](https://www.nature.com/articles/nmeth0910-665)

### SC-49

**E3 · editorial｜Wong, B. (2011). “Layout.” Nature Methods, 8, 783.** 讨论网格、比例、层级和布局如何澄清复杂信息；用于对齐、分组和空白实践，不作为 12 列网格或具体边距的因果依据。DOI: 10.1038/nmeth.1711. [出版页](https://www.nature.com/articles/nmeth.1711)

### SC-50

**E3 · editorial｜Krzywinski, M., & Cairo, A. (2013). “Storytelling.” Nature Methods, 10, 687.** 讨论通过聚合、顺序和语境形成数据故事；用于证据序列和视觉叙事，同时应与科学完整性约束并用，不能为追求“完美故事”排除反例。DOI: 10.1038/nmeth.2571. [出版页](https://www.nature.com/articles/nmeth.2571)

### SC-51

**E3 · editorial｜Krzywinski, M., & Altman, N. (2013). “Importance of being uncertain.” Nature Methods, 10, 809–810.** 用于强调分布、抽样变异和估计不确定性不能在极简化中被隐藏。DOI: 10.1038/nmeth.2613. [出版页](https://www.nature.com/articles/nmeth.2613)

### SC-52

**E3 · editorial｜Krzywinski, M. (2013). “Labels and callouts.” Nature Methods, 10, 275.** 支持标签就近放置、一致对齐、减少共同文本重复以及让 callout 关系无歧义；用于降低 legend switching 和复杂示意图的搜索成本。DOI: 10.1038/nmeth.2405. [出版页](https://www.nature.com/articles/nmeth.2405)

### SC-53

**E3 · editorial｜Nature Methods (2026). “Points of View, anew.” Nature Methods, 23, 1069.** 说明重启后的系列继续以匹配数据类型、透明解释、评估不确定性和可重复性为目标；用于将 Points of View 作为持续更新的科学可视化实践来源，而非单一模板。DOI: 10.1038/s41592-026-03143-5. [全文](https://www.nature.com/articles/s41592-026-03143-5)

### SC-06

**E4 · technical_documentation｜Microsoft Support. “Make your PowerPoint presentations accessible to people with disabilities.”** 支持唯一标题、逻辑阅读顺序、足够对比度、颜色不能作为唯一信号、无衬线字体和留白。[官方指南](https://support.microsoft.com/en-gb/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25)

### SC-07

**E4 · standard｜W3C. “Understanding Success Criterion 1.4.3: Contrast (Minimum), WCAG 2.2.”** 正常文本最低 4.5:1，大文本最低 3:1；用于机器化对比度检查。[标准说明](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum)

### SC-08

**E4 · guideline｜University of Arizona, Disability Resource Center. “PowerPoint Accessibility.”** 建议标题约 32 pt、正文至少 24 pt，并说明字体、对比度、替代文本和阅读顺序。[机构指南](https://accessibility.arizona.edu/documents-media/powerpoint)

### SC-09

**E4 · technical_documentation｜Microsoft Support. “Change the size of your PowerPoint slides.”** 确认 PowerPoint 宽屏默认比例为 16:9，宽屏尺寸为 13.333 × 7.5 英寸。[官方说明](https://support.microsoft.com/en-us/office/change-the-size-of-your-powerpoint-slides-040a811c-be43-40b9-8d04-0de5ed79987e)

## 七类报告方法

### SC-10

**E3 · guideline｜Stanford Biomedical Data Science. “Journal Club Presentation Template.”** 25 页可编辑结构，覆盖选文理由、问题、背景、目标、方法、结果、方法评价、结论、个人评议与总结；明确建议从复杂图中提取局部。[PDF](https://dbds.stanford.edu/wp-content/uploads/2023/06/journal-club-template.pdf)

### SC-11

**E3 · guideline｜University of Florida, Molecular Genetics & Microbiology. “Journal Club Presentation Tips.”** 支持白底、放大图表、少文本，以及按假设—设计—数据—解释—新问题解读每幅结果图。[PDF](https://mgm.ufl.edu/files/2014/09/Journal-club-presentation-tips.pdf)

### SC-12

**E3 · guideline｜UCSF Tetrad Program. “Research in Progress Instructions.”** 给出 3、8、12、20 分钟报告的典型页数预算，并强调演练。[网页](https://tetrad.ucsf.edu/events/ResearchinProgressInstructions)

### SC-13

**E3 · guideline｜University of Colorado Anschutz. “Work in Progress Presentation Instructions and What to Include.”** 支持按研究空白、目标/方法、已完成工作、路障、结果意义与下一步展开。[PDF](https://medschool.cuanschutz.edu/docs/librariesprovider31/academy-of-medical-educators/wip-presentation-instructions-and-what-to-include-20.pdf?sfvrsn=4b5280b9_2)

### SC-14

**E3 · guideline｜Children’s Hospital of Philadelphia Research Institute. “Works in Progress Session Presentation Guidelines.”** 强调根据项目成熟度调整内容，并清楚提出希望听众反馈的问题。[PDF](https://www.research.chop.edu/sites/default/files/web/sites/default/files/pdfs/WorksInProgress_SessionPresentationGuidelines.pdf)

### SC-15

**E3 · guideline｜Naval Postgraduate School. “A Suggested Outline for a PhD Thesis Defense.”** 以原创主张及验证为核心，给出问题、重要性、贡献、相关工作、验证、结果、影响的答辩结构。[网页](https://faculty.nps.edu/ncrowe/phd_defense_outline.htm)

### SC-16

**E3 · guideline｜University of Utah, College of Social Work. “Suggested Outline for Thesis/Dissertation Defense Presentation.”** 建议 30–40 分钟，不复述整篇论文，而是展示主要模式、结论与意义。[网页](https://socwk.utah.edu/phd/handbook-and-resources/suggested-defense.php)

### SC-17

**E3 · guideline｜MIT. “Thesis Defense.”** 以背景—问题—方法—结果—结论为紧凑骨架，并强调让非细分方向的听众理解研究意义。[网页](https://web.mit.edu/21.guide/th-defen.htm)

### SC-18

**E3 · guideline｜St. Lawrence University Libraries. “Presenting Your Research Proposal.”** 将方案汇报定位为对问题和方法的公开检验，要求说明已有知识、工作假设、方法与需要的反馈。[网页](https://library.stlawu.edu/guide/presenting-your-research)

### SC-19

**E3 · guideline｜MIT OpenCourseWare. “Lecture 3.2: Research proposal presentations.”** 生物工程课程的方案汇报教学材料，用于校核提案结构和现场说服任务。[课程资源](https://ocw.mit.edu/courses/20-109-laboratory-fundamentals-in-biological-engineering-fall-2007/resources/lec3_2_atissa/)

### SC-20

**E3 · guideline｜Pacific Symposium on Biocomputing. “Top 10 Suggestions for a Good Oral Presentation.”** 针对 10 分钟学术报告，强调只保留相关视觉、浅底深字、大字号、图优于表、突出意义并照顾跨领域听众。[PDF](https://psb.stanford.edu/previous/psb21/conference-materials/top10.pdf)

### SC-21

**E3 · guideline｜University of California, Merced, Physics. “Guidelines for a 10-minute scientific talk.”** 支持尽早提出问题、压缩方法、把时间集中到结果与意义。[PDF](https://physics.ucmerced.edu/sites/physics.ucmerced.edu/files/page/documents/talk_guidelines.pdf)

### SC-22

**E3 · guideline｜Georgia State University. “Literature Review Presentation.”** 明确要求按比较、冲突、改进与开放问题综合，而非逐篇论文串讲，并要求为来源和图像署名。[网页](https://hallertau.cs.gsu.edu/~mweeks/lit_review_pres_only.html)

### SC-23

**E3 · guideline｜Texas A&M University Writing Center. “Literature Review Move Analysis.”** 用于把综述组织为研究领域、关系与空白的论证移动；资源许可为 CC BY-NC 3.0。[教学资源](https://oaktrust.library.tamu.edu/items/8b920374-0241-4f20-8e6f-bcd68f83a5b8)

### SC-24

**E3 · guideline｜University of Central Florida Pressbooks. “Writing the Literature Review.”** 支持综述必须形成论点和综合框架，而不是独立摘要的堆叠。[开放教材](https://pressbooks.online.ucf.edu/strategies2e/chapter/writing-the-literature-review/)

## Skill 与生成工具

### SC-25

**R · implementation_reference｜Anthropic. `skills/skills/pptx/SKILL.md`.** 开源演示文稿 skill 的一手规范；可借鉴视觉约束、渲染—检查—修复闭环和溢出零容忍。[GitHub](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md)

### SC-26

**R · implementation_reference｜HubertHua. `Presentation-Slides/SKILL.md`.** 展示“内容判断层”和稳定生成引擎分离、确定性 QA 的工程模式。[GitHub](https://github.com/HubertHua/Presentation-Slides/blob/main/SKILL.md)

### SC-27

**R · implementation_reference｜hunkim. `slide-skill`.** 轻量、少依赖的判断型 slide skill；用于比较极简 Skill 与完整工具链的边界。[GitHub](https://github.com/hunkim/slide-skill)

### SC-28

**R · implementation_reference｜jiandong. `pptx-skills`.** 展示模板抽取、图表和构建脚本模块化的 CLI 组织方式。[GitHub](https://github.com/jiandong01/pptx-skills)

### SC-29

**R · technical_documentation｜OpenAI Codex built-in Skill Creator specification.** 本机文件 `C:\Users\dell\.codex\skills\.system\skill-creator\SKILL.md`；规定 skill 的渐进披露、`SKILL.md` 前置元数据、`scripts/`、`references/`、`assets/` 分工以及创建/验证流程。该条是安装环境的一手规范，不是公开网页。

### SC-30

**R · technical_documentation｜OpenAI Developers. “Skills: create.”** 说明 Skill 可作为目录或 ZIP 上传并进行版本化。[官方 API 参考](https://developers.openai.com/api/reference/python/resources/skills/methods/create)

### SC-31

**R · technical_documentation｜PptxGenJS. “Speaker Notes.”** 说明通过 `slide.addNotes()` 写入备注，并给出分段文本示例。[官方文档](https://gitbrent.github.io/PptxGenJS/docs/speaker-notes.html)

### SC-32

**R · technical_documentation｜python-pptx documentation. “Presentations.”** 说明可创建和修改 `.pptx`；用于定义解析既有幻灯片和 OOXML 保真边界。[官方文档](https://python-pptx.readthedocs.io/en/stable/user/presentations.html)

### SC-33

**R · technical_documentation｜PyMuPDF documentation. “The Basics.”** 支持 PDF 文本、图像、页面渲染与 OCR 工作流，用于论文输入解析和 panel 裁切。[官方文档](https://pymupdf.readthedocs.io/en/latest/the-basics.html)

### SC-34

**R · technical_documentation｜The Document Foundation. “LibreOffice Impress Guide.”** 用作可选的无界面 PPTX→PDF 转换与兼容性验证依据。[PDF](https://documentation.libreoffice.org/assets/Uploads/Documentation/en/IG70/IG70-ImpressGuide.pdf)

### SC-35

**R · technical_documentation｜OpenAI Developers. “Using GPT-5.4 / latest model guidance.”** 支持保持提示指令精简、避免重复，并在小改动后重跑代表性评测。[官方指南](https://developers.openai.com/api/docs/guides/latest-model)

### SC-36

**R · technical_documentation｜OpenAI API Reference. “Grader models.”** 说明可组合模型、Python、字符串、标签和相似度 grader；用于自动与人工混合测评设计。[官方参考](https://developers.openai.com/api/reference/ruby/resources/graders/subresources/grader_models)

## 模范样例与测评语料

### SC-37

**X · example_corpus｜Andrews University Honors. “Thesis Presentation Slideshows.”** 多学科答辩样例集合，页面注明经作者许可展示；适合测试领域迁移，不等同于质量金标准。[样例库](https://www.andrews.edu/services/honors/research/thesis-presentation-slideshows.html)

### SC-38

**X · example_corpus｜SERC/Carleton College. “Group meeting guidelines and rubric.”** 公开的组会规范与评分表，许可为 CC BY-NC-SA 3.0；适合构建 Research Update 人工 rubric。[资源页](https://serc.carleton.edu/details/files/458306.html)

### SC-39

**X · example_corpus｜Dan Ellis, Columbia University. “Talks.”** 真实学术演讲档案，可用于会议报告的叙事密度和视觉节奏抽样，不直接复制素材。[样例库](https://www.ee.columbia.edu/~dpwe/talks/)

### SC-40

**X · example_corpus｜University of New Hampshire Scholars’ Repository. “Thesis defense presentation” (example record).** 机构库中的答辩演示样例，用于验证长篇论文向口头报告压缩的方式。[记录页](https://scholars.unh.edu/thesis/1411/)

## Lee 2026 基准的内容来源

### SC-54

**E3 · consensus_definition｜Raja, S. N., et al. (2020). “The revised International Association for the Study of Pain definition of pain.” Pain, 161(9), 1976–1982.** 将疼痛界定为与实际或潜在组织损伤相关或相似的不愉快感觉与情绪体验，并强调疼痛是个人体验；用于避免把疼痛简化为单一感觉强度。DOI: 10.1097/j.pain.0000000000001939. [PubMed](https://pubmed.ncbi.nlm.nih.gov/32694387/)

### SC-55

**E1 · primary_research｜Baliki, M. N., et al. (2006). “Chronic pain and the emotional brain: specific brain activity associated with spontaneous fluctuations of intensity of chronic back pain.” Journal of Neuroscience, 26(47), 12165–12173.** 通过连续评分研究慢性背痛自发强度波动；Fig. 1A–B 展示实际评分轨迹及 sustained/increasing phase，可直接支撑短时间尺度背景页。DOI: 10.1523/JNEUROSCI.3576-06.2006. [文章与 Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4177069/)

### SC-56

**E1 · primary_research｜Wager, T. D., et al. (2013). “An fMRI-based neurologic signature of physical pain.” New England Journal of Medicine, 368, 1388–1397.** 建立跨个体训练与验证的诱发热痛神经 signature；用于界定 group decoder 的代表性能力与任务边界。DOI: 10.1056/NEJMoa1204471. [PubMed](https://pubmed.ncbi.nlm.nih.gov/23574118/)

### SC-57

**E1 · primary_research｜Lee, J.-J., et al. (2021). “A neuroimaging biomarker for sustained experimental and clinical pain.” Nature Medicine, 27, 174–182.** 基于多研究、多样本构建并外部验证持续疼痛的跨个体 signature；Fig. 1a–b 明确给出研究问题、群体模型开发、模型选择与独立测试流程，可作为 prior-art 页的直接视觉证据。DOI: 10.1038/s41591-020-1142-7. [文章与 Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8447264/)

### SC-58

**E1 · methods_research｜Novelli, L., & Razi, A. (2022). “A mathematical perspective on edge-centric brain functional connectivity.” Nature Communications, 13, 2693.** 将 edge time series 定义为标准化 BOLD 信号的逐时点乘积，并说明静态相关可由其时间平均得到；用于术语护栏：瞬时共同波动不等于已证明的稳定功能连接。DOI: 10.1038/s41467-022-29775-7. [全文](https://www.nature.com/articles/s41467-022-29775-7)

### SC-59

**E1 · primary_research｜Lee, J.-J., et al. (2026). “Personalized brain decoding of spontaneous pain in individuals with chronic pain.” Nature Neuroscience.** 当前本地端到端基准论文；用于核对个体内解码、edge time series 表述、跨人迁移和作者限定。DOI: 10.1038/s41593-026-02221-3. [出版页](https://www.nature.com/articles/s41593-026-02221-3)

## 局限

本次检索未穷尽所有学科、语言和无障碍标准，也不是 PRISMA 系统综述。E1 研究多来自工程或医学教育，样本、讲者、课程和复合干预限制了对不同科研场景的外推；E2 研究提供可迁移机制，但不直接证明具体 PPT 参数。字号、页数、边距和时间预算主要是机构建议或 `P` 级默认，必须服从场地、屏幕、院系规定和听众距离。E3 专栏和指南负责实践转译，不与受控实验等价。公开样例存在幸存者偏差；项目只提取结构与质量维度，不把单个样例的风格当作默认模板。后续版本应记录各数据库候选数量、纳入/排除理由，并引入中文报告、不同 STEM/社科领域和不同图形素养听众的盲评样本。
