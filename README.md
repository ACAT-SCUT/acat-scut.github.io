# ACAT @ SCUT

华南理工大学先进计算体系结构团队网站。

正式站：https://acat-scut.github.io/

`site/` 是 GitHub Pages 发布的目录。首页动态、研究方向与论文目录由数据生成，其他内容可直接编辑。

- `index.html`：团队简介、研究方向和招生与联系。
- `content/news.json`：首页动态。按月份排序，最近五条直接显示，其余放入往期折叠区。
- `content/research.json`：五个研究方向的说明、相关课题和代表论文 ID。
- `content/publications.json`：经整理的论文目录。新增条目时，填写稳定 ID、题名、作者、出处、年份和来源链接，`topics` 可以关联多个方向，可空。已有 ID 同时是公开锚点，更新题名或卷期时沿用它。
- `site/research.html`、`site/publications.html` 的正文由 `scripts/build_catalog.py` 生成。科研项目在 `site/projects.html`。
- `people.html`：团队负责人、在校成员与往届成员。成员状态以团队确认的名录为准。
- `join.html`：招生及应聘入口。
- `content/maintenance.md`：统计口径、目录更新注意事项和素材署名。

本地验证：

```sh
python3 scripts/build_catalog.py
python3 scripts/check.py
python3 -m http.server 8765 --directory site
```

浏览器访问 http://localhost:8765/ 。提交到 `main` 后，GitHub Actions 检查站内链接并发布 `site/`。
