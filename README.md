# ACAT @ SCUT 网站维护手册

这是华南理工大学计算机科学与工程学院先进计算体系结构团队（ACAT）的公开网站，供申请者、学术同行和合作单位了解团队、查找论文和获取联系方式。网站首期以团队提供的介绍材料、项目和成员名录为基础，论文目录以林伟伟教授的公开学术档案为检索入口，结合论文原文与出版方记录整理。

正式站由 GitHub Pages 托管。向 `main` 提交变更后，GitHub Actions 生成页面、检查链接并发布 `site/`。维护手册、内容源数据和核对笔记保留在仓库根目录下对应位置。[正式站](https://acat-scut.github.io/) · [网站仓库](https://github.com/ACAT-SCUT/acat-scut.github.io)

## 接手维护

建议由团队指定一位固定维护人，负责收集更新、核对信息和跟进部署。成员状态、招生口径、团队统计和合作项目信息由团队负责人或相关老师确认。交接时把仓库维护权限、最近一次成功部署、待核对事项和对应联系人交给下一位维护人。更新时机可跟随团队工作节奏。论文或获奖消息在结果确认后更新，成员和招生信息在招新、入学和毕业时集中核对。

## 信息更新原则

- **首页简介和合作。** 依照团队确认的介绍材料更新机构、人员、合作与荣誉。涉及「近五年」等统计时，核对起止区间和口径，区分团队数据与个人数据。新增合作企业、项目名称及进展须经相关老师确认可公开。
- **最新动态。** 保留有明确日期和出处的团队进展，例如重要论文录用、奖项、学术荣誉或项目进展。日期写事件实际发生的月份，区分录用、在线发表和正式刊出。正文交代人、事和结果，有论文、获奖名单或官方报道时附对应链接。首页自动显示最新五条，其余可展开。
- **研究方向和项目。** 按老师确认的方向、研究内容与课题对应关系更新。状态标为「预研」的课题，按确认进展再修改。项目名称、类别、周期和资助信息以获准公开的立项材料为准。
- **论文成果。** 用 Google Scholar 发现条目，优先以出版方、正式论文集、DOI 或论文原文核对作者、题目、出处和年份。检查同一成果的预印本、会议版和期刊扩展版，避免重复收录。只添加内容确实对应的方向标签。完整核查并更新目录后，把 `source.date` 改为本次收录截止日期。若只校正个别条目，沿用已有日期。
- **成员、招生和联系方式。** 成员按在校、往届及入学年级维护。毕业去向、肖像和成员资料采用已确认可以公开的版本。招生类别、应聘要求、邮箱和办公地址以团队或学院确认的信息为准。
- **素材与来源。** 采用团队提供或获准公开的图片及二维码。核对来源、统计口径和待确认事项记入仓库的 [维护笔记](content/maintenance.md)，公开页面保留访客用得上的论文、报道及联系入口。

## 内容改在哪里

| 要更新的内容 | 编辑位置与要点 |
| --- | --- |
| 首页简介与联系 | [site/index.html](site/index.html) 的 `#about` 和 `#join`。邮箱或地址调整时一并核对加入页。 |
| 首页动态 | [content/news.json](content/news.json)。每条填写 `month`（`YYYY-MM`）和 `parts`，按阅读顺序填写 `text`，有链接的文字同时填写 `url`。 |
| 相关学习资料 | [content/resources/](content/resources/)。每个方向一份 JSON，按分类顺序呈现。参见下文。 |
| 研究方向 | [content/research.json](content/research.json)。`title` 和 `summary` 用于首页及方向页，`short` 用于方向目录与论文标签，`projects` 填课题名及可选的项目锚点和状态，`featured` 引用代表论文 ID。沿用既有方向 ID，例如 `llm`。 |
| 论文目录 | [content/publications.json](content/publications.json) 的 `records`。新增条目填写稳定的 `id`、`title`、`authors`、`venue`、`year` 和 `url` 或 `scholar`。`topics` 可填多个方向 ID，也可留空数组。题名或卷期更新时沿用原 `id`，以免旧链接失效。 |
| 科研项目 | [site/projects.html](site/projects.html)。维护纵向、横向课题条目，沿用已有 `project-*` 锚点，检查研究方向中的链接。 |
| 团队成员 | [site/people.html](site/people.html)。院系、导师资料及在校、往届名录在此维护。每个入学年级内按博士、硕士分行，有成员的类别才展示。毕业后移到往届相同年级和类别。 |
| 加入与联系 | [site/join.html](site/join.html)。维护招生与应聘信息，核对学院公告和首页联系入口。 |
| 侧边栏与公众号 | 侧边栏在各个 `site/*.html` 中。改导师入口、公众号名称或二维码时，搜索对应文案或文件名逐页更新，包含 404 页面。二维码位于 [site/assets/abc-wechat-qrcode.png](site/assets/abc-wechat-qrcode.png)。 |
| 累计访问 | [site/site-visit-counter.js](site/site-visit-counter.js) 为正式站的各内容页加载同一个 Hits.sh 计数。新增页面时沿用 `<footer>` 并引入该脚本，保留现有服务地址的路径以沿用历史累计值。 |

首页 `NEWS` 和 `RESEARCH` 标记内的片段，以及 [研究方向页](site/research.html) 和 [论文成果页](site/publications.html) 的 `<main>` 正文由 [scripts/build_catalog.py](scripts/build_catalog.py) 生成。更新这些内容时先改源数据，再运行生成脚本。页面外层的侧边栏和页脚可直接编辑。

## 本地检查和发布

在仓库根目录使用 Git 和 Python 3.12（与部署环境一致）。

```sh
python3 scripts/build_catalog.py
python3 scripts/check.py
git diff --check
python3 -m http.server 8765 --directory site
```

1. 打开 [本地预览](http://localhost:8765/)，用桌面和手机宽度查看本次改动。核对首页动态日期与折叠、各方向及相关课题、二维码和联系方式。更新论文时再试一下方向筛选、搜索和论文链接。
2. 检查 `git diff`，一并提交源数据和生成后的 HTML。多人维护时建议通过拉取请求请另一位维护人核对。确认后合入 `main`。
3. 在 GitHub Actions 的 [Deploy laboratory website](https://github.com/ACAT-SCUT/acat-scut.github.io/actions/workflows/pages.yml) 确认部署成功，然后打开正式网址核对改动。构建失败时先查看失败步骤并修正，必要时用 Git 的 `revert` 恢复上一版并重新部署。

## 学习资料的维护

五个研究方向的资料文件与方向 ID 同名。首页和研究方向页都可直达对应资料页。生成时沿用研究方向页的侧栏与页脚。只改源文件，再运行 `python3 scripts/build_catalog.py` 和 `python3 scripts/check.py`。生成的 `site/resources/*.html` 要随源文件一起提交。

每个分类有 `title` 和 `items`。每项依次填写名称、中文简介、链接字典。团队自己的著作、论文或开源项目在末尾加 `true` 显示 ACAT 标记。

```json
["CycleNet", "通过可学习的周期分量建模时间序列。", {"代码": "https://github.com/ACAT-SCUT/CycleNet"}, true]
```

优先链接作者、出版方、官方项目和数据发布平台。保留经典文献，定期复核项目迁移、数据访问条件及教材新版。不要上传组内报告、受限网盘或个人账号链接。每学期请各方向维护人抽查外链，尤其检查论文、代码、数据是否分别指向正确的版本。站内检查只覆盖本地路径和锚点。上线前查看桌面目录定位、手机方向切换、资料搜索与清空搜索后的完整列表。

### 方向任务示意图

五页图文说明由 `content/task-examples.json` 提供。在 `scripts/task_figures.py` 更新相应示例，运行 `python3 scripts/task_figures.py` 后再生成网站。图中数字均为教学示例。核对图、正文、图像替代文本的时间与单位，并在手机和桌面测试放大。 每个示例的 `related` 列出对应方向的资料名称，须与条目名称完全一致。更名时同步更新，避免页内链接失效。
