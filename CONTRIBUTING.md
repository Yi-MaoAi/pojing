# 参与贡献

欢迎提交 Issue 与 Pull Request，重点欢迎：

- 模型卡原文校勘（附通行本出处）
- 适用场景与不适用场景的边界补充
- 脱敏案例与实测反馈

提交前请执行：

```bash
python scripts/validate_cards.py
python -m unittest discover -s tests -v
```

请勿提交源 PDF、OCR 全文、现代解读文字或任何未经脱敏的真实案例（单位名、人名、邮箱、合同细节）。所有贡献默认按 `LICENSE`（Pojing Community License v1.0）授权。
