# 贡献说明

- 不提交真实 API 地址、密钥、鉴权头、私人文献或本地运行数据库。
- 新功能应兼容现有训练、风格包导入导出、两阶段翻译和其他作家隔离。
- 林纾专用资料不得注入其他作家的提示词或导出包。
- 涉及生成流程的修改需使用 Mock Provider 添加测试，不把 Mock 结果描述成真实模型质量。
- 提交前运行：
  - `python qinnan/scripts/check_release_secrets.py .`
  - `cd qinnan && python -m unittest discover -s tests -v`
