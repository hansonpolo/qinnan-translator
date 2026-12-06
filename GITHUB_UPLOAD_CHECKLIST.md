# GitHub 上传前检查清单

当前状态：本目录即已上传版本，远端 `hansonpolo/qinnan-translator`，分支 `main`。以下核对项按实际执行结果勾选。

- [x] 上传的是本目录，不是原工作副本。
- [x] `python qinnan/scripts/check_release_secrets.py .` 返回 `passed`（659 文件）。
- [x] 不存在 `.env`、`secret.key`、运行中的 `qinnan.db`、日志或个人文献。
- [x] `qinnan/seed/qinnan.seed.json` 显示 API 配置、调用、文件、训练与翻译任务均为 0。
- [x] 单文件不超过 GitHub 100 MiB 限制；`qinnan.seed.db` 约 37 MB，未超 50 MiB 警告线。
- [ ] 风格包中的语料摘录、译文、图片和研究资料允许公开。**（仅私有仓库可见，公开前须逐项确认）**
- [x] 已阅读 `.gitignore`，本地运行产生的数据库不会进入后续提交。
- [x] 已在干净目录完成首次启动，网页中 API 配置为空，风格包可以读取。
- [x] `python -m unittest discover -s tests -v` 全部通过（28 项）。
- [x] 源码许可证已选择：MIT（见 `LICENSE`），第三方材料范围见 `THIRD_PARTY_NOTICES.md`。

## 上传记录

- 首次提交：见 Git 历史；所有提交作者与提交者均使用 `hansonpolo@users.noreply.github.com`。
- 远端文件数：661（含许可证与第三方授权说明）。
- 敏感路径（`.env` / `secret.key` / 运行库 / 日志）：0 命中。
- 原库实际 API 地址、加密密钥和本机密钥的定向字节扫描：0 命中。
- 本机 `github.com:443` 不可达，推送经 SSH（`github.com:22`）完成。
- Actions `test` 工作流：success。

首次提交命令（已完成，保留作参考）：

```bash
git init
python qinnan/scripts/check_release_secrets.py .
git add .
git status
```
