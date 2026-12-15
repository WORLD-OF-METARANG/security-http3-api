# [MR-INFRA-03-CI] Automated HTTP/3 + Dual-Hop mTLS Zero-Override Security Auditor & CI Gate Integration
# [MR-INFRA-03-CI] استقرار ممیز خودکار امنیت HTTP/3 + mTLS دوطرفه و اتصال به گیت Zero-Override در `security-http3-api`

## 1. Summary | خلاصه تغییرات
- **EN:** Provisioned `metarang.dna.json` and `AGENTS.md`, locked `ai-spec-gate` behind `security-gate` in `.github/workflows/metarang-core.yml`, added `policies/http3-zero-override-policy.json` and `configs/Caddyfile.h3-strict`, and implemented the automated Python Zero-Override auditor (`scripts/validate_http3_security.py`) and unit test suite (`tests/test_http3_security_policy.py`).
- **FA:** استقرار شناسنامه معماری `metarang.dna.json` و راهنمای `AGENTS.md`، اتصال اجباری `ai-spec-gate` به `security-gate` در ورک‌فلو، ایجاد خط‌مشی ماشین‌خوان `http3-zero-override-policy.json` و کانفیگ سخت‌سازی‌شده `Caddyfile.h3-strict` به همراه اسکریپت ممیزی خودکار و تست‌های واحد پایتون.

## 2. Verification | اعتبارسنجی
- `python scripts/validate_http3_security.py` -> 100% PASS
- `pytest` -> 100% PASS
