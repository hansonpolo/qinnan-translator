# 琴南翻译器（Qinnan Literary Studio）

可本地运行的作家翻译风格语料治理、风格包管理与两阶段文学翻译系统。完整程序位于 [`qinnan/`](qinnan/)。

本项目把“训练”实现为语料清洗、整部作品隔离、伪平行样本、文体统计、规则回查、样例索引、风格包生成、验证与盲评；**不是 SFT、LoRA 或模型权重微调**。

## GitHub 上传版说明

此目录是独立的上传版本，不包含原工作副本中的 API 地址、API Key、模型调用记录、个人文献、训练过程、翻译记录、运行日志或本地虚拟环境。

- 首次默认启动会从 `qinnan/seed/qinnan.seed.db` 初始化 21 个风格包、1197 条规则和 2500 个样例。
- 初始化种子中 API 配置、模型调用、上传文献、训练任务和翻译任务均为空。
- 下载者在网页填写的 API 信息只写入本机 `qinnan/data/qinnan.db`，该文件和 `secret.key` 均被 `.gitignore` 排除。
- 原项目及其中正在使用的 API 配置没有因制作此上传版而被修改。

## Windows 启动

推荐 Python 3.11：

```powershell
cd qinnan
.\run_windows.ps1
```

脚本会创建本地 `.venv`、安装依赖并启动服务。以后可跳过重复安装：

```powershell
.\run_windows.ps1 -SkipInstall
```

## macOS / Linux 启动

```bash
cd qinnan
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
./run.sh
```

打开 <http://127.0.0.1:8765>。API 文档位于 <http://127.0.0.1:8765/api/docs>。

## 使用顺序

1. 在“API 与模型”中填写自己的 OpenAI 兼容服务配置。系统不预置生成模型。
2. 在“文献翻译”上传待译文献并选择已发布风格包。
3. 非林纾作家默认从原文直接翻译为作家风格，一次调用完成；也可主动选择“两阶段”。
4. 林纾模式强制执行“外文 → 普通中文 → 林纾风格译文”两阶段流程。
5. 需要林译式有限增益时，显式选择“林译式译写/演述”；忠实与严格忠实模式仍禁止实质增补。
6. 如需训练新风格，从“语料训练”的独立入口上传语料并新建任务。

林纾包额外使用两份灵魂资料作为内在情感与人格底色，并使用原文—林译对照手册指导译法。灵魂资料禁止进入译文；系统带泄漏检查和一次纠正重试。

## 安全与隐私

- 不要在源码、README、提示词或 `.env.example` 中写真实 API 地址或密钥。
- 本地 `.env`、`qinnan/data/qinnan.db`、`secret.key`、日志、上传文献和任务目录均不纳入 Git。
- 风格包不包含数据库和账户配置，但可能含语料摘录。公开前仍须确认语料、译文和研究资料的公开授权。
- 若密钥曾经被提交到 Git 历史，仅删除文件不够：应立即轮换密钥，并按需要清理历史。

详见 [`SECURITY.md`](SECURITY.md) 和 [`GITHUB_UPLOAD_CHECKLIST.md`](GITHUB_UPLOAD_CHECKLIST.md)。

## 上传前检查

在仓库根目录运行：

```bash
python qinnan/scripts/check_release_secrets.py .
```

脚本检查常见密钥、加密令牌、鉴权头、已配置服务商地址、运行时文件、ZIP 内容和 GitHub 单文件大小限制。它是高置信度检查，不替代人工审查。

## 测试

```bash
cd qinnan
python -m unittest discover -s tests -v
```

测试使用临时目录与显式 Mock Provider，不需要真实 API。完整说明见 [`qinnan/README.md`](qinnan/README.md)。

## 许可证

程序源代码采用 [MIT 许可证](LICENSE)，Copyright (c) 2026 Lu Ruihan (hansonpolo)。

**语料、译文、研究资料与风格包数据不在 MIT 授权范围内**，其权利状态随来源而定，详见 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。若要把本项目用于商业发布，请先逐项确认所引材料的授权。
