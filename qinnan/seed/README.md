# 首次启动种子

`qinnan.seed.db` 是公开仓库专用初始化数据库，不是任何用户的运行库备份。

保留内容：21 个风格包、1197 条规则、2500 个样例。

清空内容：API 配置、API 地址、加密 API Key、模型调用、个人文献、训练任务、翻译任务、日志、导出记录和其他运行历史。

生成后已执行 `VACUUM`、SQLite 完整性检查和原 API 值定向字节扫描。`qinnan.seed.json` 保存数量、大小与 SHA256。

默认启动时，`app/db.py` 将种子复制到 `../data/qinnan.db`。该运行库被 Git 忽略；自定义 `QINNAN_DATA_DIR` 的隔离环境不自动导入种子。

如需从自己的本地运行库重新生成公开种子：

```bash
python scripts/sanitize_seed.py /path/to/private/qinnan.db /path/to/new/qinnan.seed.db
```

输出路径必须不存在，脚本不会覆盖源库或已有种子。生成后仍须运行完整敏感信息扫描。
