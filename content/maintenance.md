# 网站内容维护

此文档供维护时核对研究方向、成员名录、论文目录和素材。

## 团队与成员

- 首页团队规模、经费、项目、论文、专利及奖项数字采用团队概况与导师介绍 PPT 的口径。项目、经费和论文数量对应材料中的近五年范围。更新数字时须与团队确认统计区间，团队统计与导师个人统计分别维护。
- 五个方向和课题依据林伟伟教授的「主要研究课题与方向」PPT 及 2026 年 12 月 1 日的团队网站审阅意见。算电协同技术与平台研究标为预研，后续以实际进展更新。可对照[学院博士后导师介绍](https://www2.scut.edu.cn/cs/2026/0411/c39840a624209/page.htm)。
- 导师履历、项目与联系信息参考[学院主页](https://www2.scut.edu.cn/cs/2017/0629/c22284a328098/page.htm)和[学者网主页](https://www.scholat.com/linweiwei)。
- 成员分类与入学年级沿用 2026 年 11 月团队评审稿。9 位往届成员的去向来自团队提供的毕业生介绍。博士和硕士按在团队就读阶段归类。学位类别主要沿用[团队评审名录](https://github.com/ACAT-SCUT/acat-preview/blob/main/people.html)，李董东的博士类别见[论文作者简介](https://crad.ict.ac.cn/cn/article/pdf/preview/10.7544/issn1000-1239.202220148.pdf#page=30)，吴文泰的硕士阶段见[暨南大学教师主页](https://faculty.jnu.edu.cn/xxkxjsxy/wwt/list.htm)。换届时核对身份和去向，再调整名单。

## 论文目录

- 2026-12-20 核对林伟伟教授 Google Scholar 的 343 条记录，按条目 ID 和规范化题名比对，结合 Crossref、OpenAlex 的 DOI、作者、单位与合著者补录 11 项，目录共 297 项。Arbitrator 与 InterfaceRCA 补上 Scholar 入口。TACR 为 SSRN 预印本，若正式发表须合并版本。Deep Feature Learning for Liver Tumor Diagnosis 的作者归属待确认，暂未收录。历史统计 matched_curated 和 crossref_enriched 沿用首次整理时的数值。
- [林伟伟教授的 Google Scholar 档案](https://scholar.google.com/citations?user=IWsha94AAAAJ&hl=en)于 2026-11-29 逐页取得 342 条公开记录。该次整理收录 284 条。处理时合并已识别的译名重复及部分预印本，留出专著、更正和归属存疑条目，并补入可核实的漏收成果。
- [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)可按 ORCID `0000-0001-6876-1795` 校对书目。匹配题名时同时检查作者和出处。已核实卷期的记录优先采用正式年份，已在线公开但编入未来卷期的记录标注卷期年份。
- 下次核对同名条目时，优先看原文署名与机构。2017 年保险大数据随机森林的同题记录分别来自期刊及会议目录，会议记录待核对 DOI 和版本关系。历史条目可能保留 Scholar 作者缩写或缺少年份。
- SparseTSF 的[会议版](https://proceedings.mlr.press/v235/lin24n.html)与[期刊扩展版](https://doi.org/10.1109/TPAMI.2025.3602445)分开保留。Surgery 使用 [ICML 正式论文集](https://proceedings.mlr.press/v306/liu26cf.html)。
- 年份容易混用的例子包括 [NoSPF](https://doi.org/10.1109/TC.2025.3624486)、[PAWSSP](https://doi.org/10.1109/TSC.2025.3643326)和 [Prodigal](https://doi.org/10.1016/j.knosys.2025.114903)。[TEVP](https://doi.org/10.1016/j.future.2024.07.020)是 2024 年论文，2026 年的日期对应期刊遴选动态。
- 论文题名、作者、出处和 DOI 统一维护在 `publications.json`。代码、论文原文和讲解可直接挂在对应成果条目。

## 首页动态

- [2023 年教育部获奖名单](https://www.moe.gov.cn/srcsite/A08/s5672/202404/W020240429313052029606.pdf)第 32 项为黄惠康团队。[2024 年教育部获奖名单](https://www.moe.gov.cn/srcsite/A08/s7056/202504/W020250418329167485311.pdf)第 34 项为钟浩城团队。
- [沈力的中山大学教师主页](https://scst.sysu.edu.cn/teacher/ShenLi)确认 Surgery 入选 Spotlight。[CycleNet 官方仓库](https://github.com/ACAT-SCUT/CycleNet)将 NeurIPS Spotlight 录用记为 2024 年 9 月，将 10 月记为代码更新。
- 2026 年 11 月 Scholar 档案核对到累计被引 10,009 次。SparseTSF 与 SegRNN 的 ESI 入选消息由团队提供。
- [InterfaceRCA 出版方页面](https://link.springer.com/article/10.1007/s10586-026-06819-x)记录 2026 年 11 月 16 日在线发表，正式卷期为 2027 年。

## 素材署名

沿用项目既有素材，权利归原权利人所有；本项目不另行授予图片许可。

| 文件 | 原有来源 |
|---|---|
| `acat-logo.png` | [ACAT-SCUT 组织头像](https://github.com/ACAT-SCUT) |
| `acat-logo-transparent.png` | 用户提供的 ACAT 透明 Logo |
| `abc-wechat-qrcode.png` | 用户提供的「ABC学术技术分享」公众号原始二维码 |
| `weiwei-lin.jpg` | [林伟伟教授学者网主页](https://www.scholat.com/linweiwei) |
| `sparsetsf-model.png` | [SparseTSF 作者官方仓库方法图](https://github.com/lss-1138/SparseTSF/blob/main/Figures/Model.png) |
| `cyclenet-overview.png` | [CycleNet 团队官方仓库方法图](https://github.com/ACAT-SCUT/CycleNet/blob/main/Figures/Figure2.png) |

论文入口图标使用 Lucide，许可见 [lucide-LICENSE.txt](../site/assets/lucide-LICENSE.txt)。

- 2026-12-12 根据林老师提供的消息补录吴海杰项目获资助、肖湘玺与都端阳论文获 AAAI 2027 录用两条动态。论文按会议年份列入 2027 年，待刊出后补正式链接。此次未重新同步 Scholar。

- 2026-12-18 根据作者提供的 OpenReview 录用决定（2026-12-17，Accept）补录 [RideBench](https://openreview.net/forum?id=9yBpZHu6LY)，按 ICLR 2027 归档。未重新同步 Scholar。
