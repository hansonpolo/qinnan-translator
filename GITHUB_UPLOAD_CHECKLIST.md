# GitHub 上传前检查清单

- [ ] 上传的是本目录，不是原工作副本。
- [ ] `python qinnan/scripts/check_release_secrets.py .` 返回 `passed`。
- [ ] 不存在 `.env`、`secret.key`、运行中的 `qinnan.db`、日志或个人文献。
- [ ] `qinnan/seed/qinnan.seed.json` 显示 API 配置、调用、文件、训练与翻译任务均为 0。
- [ ] 单文件不超过 GitHub 100 MiB 限制；超过 50 MiB 的文件已经人工确认。
- [ ] 风格包中的语料摘录、译文、图片和研究资料允许公开。
- [ ] 已阅读 `.gitignore`，本地运行产生的数据库不会进入后续提交。
- [ ] 已在干净目录完成首次启动，网页中 API 配置为空，风格包可以读取。
- [ ] `python -m unittest discover -s tests -v` 全部通过。
- [ ] 项目所有者已选择源码许可证，并确认第三方依赖与语料授权。

建议首次提交：

```bash
git init
python qinnan/scripts/check_release_secrets.py .
git add .
git status
git commit -m "Initial public release"
```

如果 Git 历史中曾出现真实密钥，请先轮换密钥并清理历史，不要把“再提交一次删除”当成完整修复。
