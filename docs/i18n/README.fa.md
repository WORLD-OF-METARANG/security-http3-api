<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 0fdeea572e9f -->
<div dir="rtl" lang="fa-IR" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / security-http3-api" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/security-http3-api" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Caddyfile (HTTP/3 QUIC), JSON Security Policy" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="fa-IR" />

![نسخه بازرسی](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![آمادگی ۴۰ مخزن](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![۸ جریان عملیاتی](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**زبان‌های رسمی (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **نقش معماری (`devops-cybersecurity` · `REPO-025`):** مرجع دروازه API بدون استثنا (Zero-Override) بر بستر HTTP/3 + QUIC + TLS 1.3 + mTLS دومرحله‌ای، پیکربندی سخت‌سازی‌شده Caddy (`configs/Caddyfile.h3-strict`)، سیاست امنیتی ماشین‌خوان (`policies/http3-zero-override-policy.json`) و ممیز خودکار پایتونی (`scripts/validate_http3_security.py`).
<!-- METARANG-7LANG-HEADER-END -->

# متاورس رنگ (متارنگ) / `security-http3-api` (`REPO-025`)

**لایه امنیتی درگاه API مقاوم در برابر حمله MitM بر بستر HTTP/3 + QUIC + TLS 1.3 + mTLS دومرحله‌ای** برای اکوسیستم ۴۰ مخزنی متن‌باز **متاورس رنگ (متارنگ)** (معماری فرامقیاس بیش از `100M+` شهروند هم‌زمان).

---

## ۱. نقش معماری و جدول طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن `WORLD-OF-METARANG/security-http3-api` (`REPO-025`، شناسه عملیاتی `REPO-019` با مجوز `AGPL-3.0-only`) تعریف‌کننده و ممیز مستمر لایه انتقال بدون استثنا و احراز هویت متقابل برای محافظت از ورودی API خارجی به شبکه سرویس‌های **متاورس رنگ (متارنگ)** است. کلاینت‌های عمومی موظف‌اند منحصراً پروتکل **HTTP/3 (RFC 9114)** را روی **QUIC v1 (RFC 9000)** در پورت `udp/443` برقرار کنند، لایه **QUIC-TLS (RFC 9001)** را با قفل سخت روی **TLS 1.3 (RFC 8446)** و غیرفعال‌سازی کامل **0-RTT** (`allow_0rtt false`) پیکربندی نمایند، و گواهی برگ کوتاه‌عمر کلاینت (`<=90d`) را از طریق **mTLS لبه** (`mode require_and_verify`) در برابر مراجع صدور اختصاصی هر کلاینت (Per-Client Issuing CA) ارائه دهند.

پس از خاتمه اتصال QUIC/TLS 1.3 عمومی و تزریق هدرهای سخت‌سازی‌شده (`Strict-Transport-Security`، `X-Content-Type-Options: nosniff` و حذف هدر `Server`)، دروازه Caddy یک اتصال **mTLS مرحله دوم (Hop-2)** مستقل را روی زیرشبکه خصوصی به مقصد `api-backend.internal` (`10.20.0.20:8443`) باز می‌کند. از آنجا که mTLS مالکیت کلید و هویت سرویس‌گیرنده را اثبات می‌کند و نه مجوز سطح کاربر را، سرویس‌های بالادستی به صورت مستقل توکن‌های **OAuth 2.1 JWT** صادرشده توسط **احراز هویت یکپارچه تونل زمان (SSO)** (`sso-core`) را با الگوریتم‌های نامتقارن قفل‌شده (`ES256`، `ES384`، `RS256`) و هدر `Idempotency-Key` برای عملیات تغییردهنده اعتبارسنجی می‌کنند. پورت‌های عمومی `tcp/80` و `tcp/443` اکیداً ممنوع هستند تا هرگونه مداخله شبکه به شکست ایمن (Fail-Closed) منجر شود و تنزل خاموش پروتکل رخ ندهد. محرمانگی به صورت گام‌به‌گام (Hop-by-Hop) است: اعتبارسنجی صحیح TLS/mTLS در برابر شنود غیرفعال، Wi-Fi مخرب و جعل فعال MitM محافظت می‌کند اما جایگزین امن‌سازی نقطه پایانی، ابطال اعتبارنامه‌های سرقت‌شده یا حفاظت در برابر مرجع گواهی آلوده نیست.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-025` (شناسه عملیاتی `REPO-019`) · `WORLD-OF-METARANG/security-http3-api` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `devops-cybersecurity` (عملیات توسعه و امنیت سایبری) | `catalog/index-40-repos.json` |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Edge-Worker` (`http3-quic-mtls-gateway`) | `catalog/index-40-repos.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` (قانون‌اساسی پایه) | `catalog/index-40-repos.json` |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`78%`** | خط پایه `audit-engine` |
| **هش کامیت پایه (`main`)** | `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` | `git rev-parse origin/main` |
| **مجوز و مالکیت** | `AGPL-3.0-only` · مالک سراسری `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **ابعاد مخزن** | **19** فایل ردیابی‌شده (شامل **3** باینری `.pyc`) · **183** خط کد/ورک‌فلو/Caddyfile (**226** خط کل کد) | اسکن AST و درخت گیت |
| **نمادهای نمایه‌شده (`code-graph`)** | **4** نماد نمایه‌شده (۱ ورک‌فلو + ۳ تابع پایتون) | اسنپ‌شات `code-graph` |
| **مجموعه آزمون خودکار** | **1** فایل آزمون (`43` خط، **3** مورد آزمون `pytest`) | `tests/test_http3_security_policy.py` |
| **همتایان قفل اتمی** | `ci-actions`, `core-microservices`, `sso-core` | مش وابستگی بین‌مخزنی |

---

## ۲. معماری بین‌مخزنی و جریان‌های عملیاتی

هر درخواست کشش (PR) که پیکربندی مرجع Caddyfile یا سیاست امنیتی JSON را تغییر دهد، پیش از انتشار به همتایان قفل اتمی (`ci-actions`، `core-microservices` و **احراز هویت یکپارچه تونل زمان (SSO)** در `sso-core`) توسط **دروازه‌های چهارگانه بدون استثنای ci-actions@v2** بازرسی می‌شود.

### ۲.۱ گراف توپولوژی بین‌مخزنی و شعاع انفجار

```mermaid
flowchart LR
    subgraph Clients["Authenticated External API Clients"]
        CLI["Per-Client Leaf Cert (<=90d)\n+ OAuth 2.1 JWT (ES256/ES384/RS256)\n+ Idempotency-Key"]
    end

    subgraph Gateway["security-http3-api (Tier-0 · REPO-025)"]
        EDGE["Caddy HTTP/3 Strict Edge\nUDP/443 ONLY · ALPN h3\nTLS 1.3 · allow_0rtt false\nmode require_and_verify"]
        POL["policies/http3-zero-override-policy.json\n(schema 2.2.0 · zero_override=true)"]
        AUD["scripts/validate_http3_security.py\n+ pytest Suite (ci-actions@v2)"]
    end

    subgraph Internal["Private Backend Network"]
        BE["api-backend.internal (10.20.0.20:8443)\nUpstream mTLS (gateway-client.crt + backend-root-ca.crt)"]
        CORE["core-microservices & sso-core"]
    end

    CLI -->|"QUIC UDP/443 (No TCP 80/443)"| EDGE
    EDGE -->|"Hop-2 mTLS (SNI: api-backend.internal)"| BE
    BE --> CORE
    POL --> AUD
    EDGE -.->|"audited on every PR"| AUD
```

### ۲.۲ توالی اجرای mTLS دومرحله‌ای و دروازه سیاست پیش از ادغام

```mermaid
sequenceDiagram
    autonumber
    participant Client as External Client (Dedicated Issuing CA)
    participant Edge as Caddy H3-Strict Gateway (UDP/443)
    participant Backend as api-backend.internal (8443)
    participant CI as ci-actions@v2 (validate_http3_security.py)

    Note over CI: Pre-Merge Zero-Override Policy Gate
    CI->>Edge: Assert h3-only, tls1.3, allow_0rtt=false, dual-hop mTLS
    Client->>Edge: QUIC Handshake (UDP/443, ALPN=h3, 0-RTT rejected)
    Edge->>Client: TLS 1.3 CertificateRequest (mode: require_and_verify)
    Client-->>Edge: Client Leaf Cert (<=90d) + OAuth2 JWT + Idempotency-Key
    Edge->>Edge: Verify client-trust-bundle.pem & inject HSTS / nosniff
    Edge->>Backend: Hop-2 mTLS (gateway-client.crt, SNI=api-backend.internal)
    Backend-->>Edge: Authenticated JSON API Response
    Edge-->>Client: HTTP/3 Encrypted Response
```

**یال‌های شعاع انفجار (`code-graph`):** مخزن `security-http3-api` ← `ci-actions` (`enforces_zero_override_http3_policy_gate`)، `core-microservices` (`protects_upstream_api_ingress_with_dual_mtls`) و `sso-core` (`enforces_oauth2_jwt_es256_es384_rs256`)؛ تحت پایش `audit-engine` (`tracks_readiness_and_policy_compliance`).

---

## ۳. کالبدشکافی کدبیس و جدول کامل نمادهای صادرشده

تمام ماژول‌های عملیاتی، ورک‌فلوها و مصنوعات سیاست روی `origin/main` (`d2f0fbb3e6d3`) در `code-graph/snapshots/repos/security-http3-api.symbols.json` نمایه‌سازی شده‌اند. ممیز انطباق منحصراً از کتابخانه استاندارد Python 3.12+ (`json`، `re`، `sys`، `pathlib`) استفاده می‌کند تا در زمان اجرا صفر وابستگی خارجی داشته باشد.

| مسیر فایل | خطوط کد (LOC) | نوع | نمادهای صادرشده و نقش سیاستی |
| :--- | :---: | :--- | :--- |
| `scripts/validate_http3_security.py` | 87 خط | `python` | `validate_policy_dict(policy)` (خط ۷)، `validate_caddyfile_text(text)` (خط ۳۷)، `run_repository_audit(repo_root)` (خط ۶۰) |
| `scripts/__init__.py` | 0 خط | `python` | نشانگر پکیج پایتون برای ایمپورت ماژول‌ها و آزمون‌ها |
| `configs/Caddyfile.h3-strict` | 36 خط | `config_or_script` | پیکربندی مرجع سخت‌سازی‌شده Caddy v2 با H3 انحصاری و mTLS دومرحله‌ای (`udp/443`، `tls1.3`، `allow_0rtt false`) |
| `policies/http3-zero-override-policy.json` | 35 خط | `json_policy` | سیاست اعلانی مرجع (`METARANG-HTTP3-ZERO-OVERRIDE`، اسکیما `2.2.0`، `zero_override: true`) |
| `tests/test_http3_security_policy.py` | 43 خط | `pytest` | ۳ آزمون: `test_canonical_repository_http3_zero_override_audit_passes`، `test_validator_rejects_0rtt_tls12_and_missing_mtls`، `test_policy_validator_blocks_override_bypass` |
| `.github/workflows/metarang-core.yml` | 60 خط | `workflow` | `MetaRang Unified Governance & CI` (فراخوانی `ci-actions@v2`) |
| `metarang.dna.json` | 65 خط | `metadata` | مانیفست ماشین‌خوان DNA مخزن (عدم انطباق طبقه‌بندی در `SEC-H3-04` ثبت شده است) |
| `requirements.txt` | 2 خط | `packaging` | اعلام صفر وابستگی خارجی زمان اجرا؛ ممیز امنیتی صرفاً با کتابخانه استاندارد |

- **`validate_policy_dict(policy)`:** کنترل `organization == "WORLD-OF-METARANG"`، `zero_override: true`، `allow_bypass: false`، قفل `required_alpn == ["h3"]`، قفل `tls1.3`، `allow_0rtt_early_data: false`، ممنوعیت TCP 80/443، `require_and_verify` در لبه، `backend_upstream_mtls: true` و `max_leaf_validity_days <= 90`.
- **`validate_caddyfile_text(text)`:** رد دستورات `allow_0rtt true`، نسخه‌های منسوخ `tls1.0/1.1/1.2` و تنزل `h1`/`h2` و الزام وجود `allow_0rtt false`، `protocols tls1.3 tls1.3`، `protocols h3`، `mode require_and_verify`، `tls_client_auth` و `tls_trusted_ca_certs`.
- **`run_repository_audit(repo_root)`:** ممیزی هم‌زمان `policies/http3-zero-override-policy.json` و `configs/Caddyfile.h3-strict` و بازگرداندن کد خروج `1` در صورت هرگونه نقض.

---

## ۴. ماتریس راستی‌آزمایی سیاست بدون استثنای HTTP/3 و mTLS دومرحله‌ای

| ویژگی قرارداد | مقدار اجباری | توجیه امنیتی |
| :--- | :--- | :--- |
| `policy_id` / `schema_version` | `METARANG-HTTP3-ZERO-OVERRIDE` / `2.2.0` | خط پایه تغییرناپذیر تحت رصد `audit-engine` |
| `zero_override` / `allow_bypass` | `true` / `false` | حذف کامل معافیت‌های موردی یا تنزل اضطراری پروتکل |
| `required_alpn` / `listen_protocol` | `["h3"]` / `udp/443` | HTTP/3 خالص (RFC 9114) روی QUIC (RFC 9000)؛ ممنوعیت کامل TCP 80 و TCP 443 |
| `min_tls_version` .. `max_tls_version` | `tls1.3` .. `tls1.3` | الزام رمزنگاری AEAD و محرمانگی پیشرو در RFC 8446 / RFC 9001 |
| `allow_0rtt_early_data` | `false` | حذف حملات بازپخش (Replay) در QUIC 0-RTT روی مسیرهای تغییردهنده |
| `edge_client_auth_mode` | `require_and_verify` | رد کلاینت‌های احراز هویت‌نشده در همان مرحله دست‌دادن QUIC لبه |
| `per_client_dedicated_issuing_ca` | `true` | امکان ابطال فوری یک کلاینت مشخص بدون تحت تأثیر قرار دادن سایر کلاینت‌ها |
| `backend_upstream_mtls` | `true` | الزام mTLS مرحله دوم (`tls_client_auth` + `tls_trusted_ca_certs`) به سمت بک‌اند |
| `max_leaf_validity_days` | `<= 90` | محدودسازی پنجره آسیب‌پذیری در صورت افشای کلید برگ X.509 |
| `token_requirements` | OAuth 2.1 JWT (`ES256`, `ES384`, `RS256`) + `Idempotency-Key` | تفکیک هویت بار کاری لایه انتقال از مجوز کاربر/دامنه و تضمین یکتاپذیری تغییرات |

### مرجع سخت‌سازی‌شده Caddyfile (`configs/Caddyfile.h3-strict`)

```caddyfile
{
	admin off
	auto_https disable_redirects
	servers udp/443 {
		protocols h3
		allow_0rtt false
	}
}

https://api.metarang.com:443 {
	bind udp/0.0.0.0

	tls /etc/metarang-pki/public/fullchain.pem /etc/metarang-pki/public/privkey.pem {
		protocols tls1.3 tls1.3
		client_auth {
			mode require_and_verify
			trust_pool file {
				pem_file /etc/metarang-pki/client-trust/client-trust-bundle.pem
			}
		}
	}

	header {
		Strict-Transport-Security "max-age=63072000; includeSubDomains; preload"
		X-Content-Type-Options "nosniff"
		-Server
	}

	reverse_proxy https://10.20.0.20:8443 {
		transport http {
			tls_client_auth /etc/metarang-pki/gateway/gateway-client.crt /etc/metarang-pki/gateway/gateway-client.key
			tls_trusted_ca_certs /etc/metarang-pki/internal/backend-root-ca.crt
			tls_server_name api-backend.internal
		}
	}
}
```

### فراخوانی برنامه‌نویسی ممیز امنیتی

```python
from pathlib import Path
from scripts.validate_http3_security import run_repository_audit

errors = run_repository_audit(Path("."))
if errors:
    raise SystemExit("\n".join(errors))
print("HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).")
```

---

## ۵. دستورات دقیق نصب، ممیزی سیاست و اجرای آزمون

اجرای موتور انطباق نیازمند **Python 3.12+** (بدون وابستگی خارجی) و ابزار `pytest` صرفاً برای اجرای مجموعه آزمون است. همیشه `PYTHONDONTWRITEBYTECODE=1` را تنظیم کنید تا فایل‌های `.pyc` تولید نشوند.

```bash
# ۱. کلون کردن مخزن و ورود به دایرکتوری
git clone https://github.com/WORLD-OF-METARANG/security-http3-api.git
cd security-http3-api

# ۲. محیط مجازی اختیاری برای نصب pytest
python3 -m venv .venv && source .venv/bin/activate
pip install pytest==9.2.0

# ۳. اجرای ممیز امنیتی بدون استثنای HTTP/3 و mTLS دومرحله‌ای
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py

# ۴. اجرای کامل مجموعه آزمون pytest (۳ از ۳ آزمون)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/

# ۵. راستی‌آزمایی اختیاری نحو Caddy v2 روی میزبان دروازه
caddy validate --config configs/Caddyfile.h3-strict --adapter caddyfile
```

خروجی مورد انتظار: `HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).` و سپس `3 passed`.

---

## ۶. ماتریس مسیرهای PKI، پورت‌های شبکه و پیکربندی زمان اجرا

استقرارهای تولیدی جداسازی سخت‌گیرانه‌ای میان PKI عمومی وب، لنگرهای اعتماد mTLS هر کلاینت و PKI داخلی بک‌اند اعمال می‌کنند. کلیدهای خصوصی سرویس‌ها باید با مجوز انحصاری مالک (`0600`) و به صورت فقط‌خواندنی مانت شوند و هرگز در کنترل نسخه ثبت نگردند.

| مؤلفه / مصنوع | مسیر دقیق یا سوکت شبکه | قرارداد عملیاتی و رمزنگاری |
| :--- | :--- | :--- |
| **گواهی و کلید عمومی API** | `/etc/metarang-pki/public/fullchain.pem` · `/etc/metarang-pki/public/privkey.pem` | گواهی برگ و زنجیره مرجع عمومی برای `DNS:api.metarang.com` (`serverAuth`، ECDSA P-256) |
| **بسته اعتماد کلاینت لبه** | `/etc/metarang-pki/client-trust/client-trust-bundle.pem` | مراجع صدور اختصاصی تأییدشده هر کلاینت (`CA:true, pathlen:0`) برای حالت `require_and_verify` |
| **احراز هویت mTLS بالادست دروازه** | `/etc/metarang-pki/gateway/gateway-client.crt` · `/etc/metarang-pki/gateway/gateway-client.key` | گواهی برگ مرحله دوم (`clientAuth`، اعتبار `<=90d`) جهت احراز هویت Caddy نزد بک‌اند خصوصی |
| **مرجع ریشه داخلی بک‌اند** | `/etc/metarang-pki/internal/backend-root-ca.crt` | لنگر اعتماد خصوصی جهت پین کردن زنجیره سرور بک‌اند (بدون `insecure_skip_verify`) |
| **سوکت ورودی عمومی** | `udp/443` (`bind udp/0.0.0.0`, `https://api.metarang.com:443`) | شنونده انحصاری QUIC/HTTP/3؛ همراه با `admin off` و `auto_https disable_redirects` |
| **پورت‌های عمومی ممنوعه** | `tcp/80`, `tcp/443` | مسدود در فایروال ابری و میزبان برای حذف کامل مسیرهای تنزل TCP و متن ساده |
| **بک‌اند خصوصی بالادست** | `https://10.20.0.20:8443` (`tls_server_name api-backend.internal`) | سرویس زیرشبکه خصوصی با اعتبارسنجی mTLS دروازه و OAuth 2.1 JWT (`ES256`/`ES384`/`RS256`) |

**پروتکل ابطال اضطراری کلاینت:** استخر اعتماد فایلی استاندارد Caddy به طور خودکار در هر دست‌دادن از سرورهای CRL/OCSP استعلام نمی‌گیرد. بنابراین هر کلاینت گواهی‌های برگ کوتاه‌عمر (`<=90d`، هدف `<=30d`) زیر یک مرجع صدور اختصاصی دریافت می‌کند؛ ابطال اضطراری با جایگزینی اتمی فایل `/etc/metarang-pki/client-trust/client-trust-bundle.pem` بدون آن مرجع صدور، اعتبارسنجی، بارگذاری مجدد Caddy و اجرای آزمون منفی دست‌دادن برای اطمینان از رد فوری پیش از رسیدن به `api-backend.internal` انجام می‌شود.

---

## ۷. حاکمیت دروازه‌های چهارگانه بدون استثنای `ci-actions@v2` و یافته‌های فعال کالبدشکافی

ورک‌فلو `.github/workflows/metarang-core.yml` **دروازه‌های چهارگانه بدون استثنای ci-actions@v2** را با ارسال صریح اسرار (`GEMINI_API_KEY` و ممنوعیت مطلق `secrets: inherit`) اعمال می‌کند:

1. **`governance` (`reusable-pr-governance.yml@v2`):** کنترل عنوان Conventional Commits، امضای حقوقی DCO (`git commit -s`)، شناسه معتبر `Citizen-ID`، اتصال به تسک `task-hub` و مجوز `AGPL-3.0-only`.
2. **`auto-ci` (`reusable-auto-ci.yml@v2`):** اجرای اعتبارسنج پایتونی، آزمون‌های `pytest`، بررسی اسکیماهای JSON و کنترل پایان‌خط سخت‌گیرانه `LF`.
3. **`security-gate` (`reusable-security-gate.yml@v2`):** اجرای Gitleaks، تحلیل ایستای Semgrep، اسکن زنجیره تأمین Trivy، کنترل پین ۴۰ کاراکتری Commit SHA اکشن‌های شخص ثالث و ممنوعیت کامل هرگونه حاشیه‌نویسی دور زدن اسکنرها.
4. **`ai-spec-gate` (`reusable-ai-spec-gate.yml@v2`, `needs: [governance, security-gate]`):** راستی‌آزمایی ترتیبی تحویل‌دادنی‌ها در برابر مشخصات `task-hub` و ثبت امتیاز XP پس از ادغام.

### یافته‌های فعال ممیزی کالبدشکافی (`AUDIT-v2026.12.19-R3` · امتیاز آمادگی `78%`)

| شناسه یافته | شدت | موقعیت | مشاهده تأییدشده کالبدشکافی | تسک هدف (`Task-UID`) |
| :--- | :---: | :--- | :--- | :--- |
| **`SEC-H3-01`** | **HIGH** | `scripts/validate_http3_security.py:7-34` | تابع `validate_policy_dict()` بخش `token_requirements` (`require_oauth2_jwt`، `allowed_jwt_algs`، `require_idempotency_key_on_mutations`) و `per_client_dedicated_issuing_ca` را بررسی نمی‌کند و اجازه عبور خاموش الگوریتم‌های ضعیف JWT (`none`/`HS256`) را می‌دهد. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-02`** | **HIGH** | `scripts/validate_http3_security.py:37-57` | تابع `validate_caddyfile_text()` بدون حذف کامنت‌های `#` عبارات باقاعده را اجرا می‌کند، کنترل‌های `admin off`، `auto_https disable_redirects`، `bind udp/0.0.0.0`، HSTS و `tls_server_name` را ندارد و `max_leaf_validity_days <= 0` را مجاز می‌داند. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-03`** | **MEDIUM** | `scripts/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | ۳ فایل بایت‌کد کامپایل‌شده Python 3.14 (`.pyc`) به دلیل نبود `.gitignore` در `origin/main` کامیت شده‌اند. | `MR-H3-02-CLEAN-PYC-AND-PIN` (P0) |
| **`SEC-H3-04`** | **MEDIUM** | `requirements.txt`, `metarang.dna.json` | پین دقیق نسخه وابستگی آزمون موجود نیست و `metarang.dna.json` با `AGENTS.md`/`audit-engine` تناقض دارد (`tier-2-domain-service` و `stateless_execution: false` در برابر `Tier-0-Constitutional` و `http3-quic-mtls-gateway`). | `MR-H3-03-DNA-METADATA-SYNC` (P1) |
| **`SEC-H3-05`** | **MEDIUM** | `configs/Caddyfile.h3-strict:29` | آدرس IP بالادست `https://10.20.0.20:8443` به صورت ثابت کدنویسی شده و کنترل `caddy validate` در CI و آزمون‌های منفی برای `protocols h1 h2` و `max_leaf_validity_days > 90` وجود ندارد. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |
| **`PERF-H3-01`** | **MEDIUM** | `configs/Caddyfile.h3-strict` | بالادست تکی ایستا فاقد استخر توزیع بار، پروب‌های سلامت فعال mTLS، تنظیم بافر UDP و محدودساز نرخ بر پایه گواهی کلاینت برای مقیاس `100M+` است. | `MR-H3-05-HYPERSCALE-UPSTREAM` (P2) |
| **`TEST-H3-01`** | **MEDIUM** | `tests/test_http3_security_policy.py` | در حال حاضر تنها ۳ آزمون `pytest` وجود دارد؛ نیاز به حداقل ۱۵ آزمون مسیر منفی برای تنزل پروتکل، دستورات کامنت‌شده، حدود اعتبار گواهی برگ، دست‌کاری الگوریتم JWT و پین CA بالادست است. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |

---

## ۸. گردش‌کار تسک‌محور `task-hub`، انتساب امتیاز XP و ارجاعات خزانه‌های حاکمیتی

پوش مستقیم به شاخه `main` مسدود است. تمامی مشارکت‌ها از گردش‌کار یکپارچه **متاورس رنگ (متارنگ)** پیروی می‌کنند:

1. **پذیرش تسک:** دریافت یا ثبت یک `Task-UID` تأییدشده در [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) به همراه زیرمسئله متناظر در این مخزن.
2. **شاخه‌گیری و راستی‌آزمایی:** ایجاد شاخه از `main`، حفظ پایان‌خط `LF`، پرهیز کامل از هرگونه استثنای درون‌خطی اسکنرها و اجرای موفق `PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`.
3. **تحویل دوزبانه تسک:** مستندسازی تغییرات در `docs/tasks/<TASK-UID>/README.md` (انگلیسی + فارسی).
4. **امضای DCO و متادیتای PR:** کامیت با `git commit -s` و درج `Task-UID`، `Citizen-ID` و `Closes WORLD-OF-METARANG/security-http3-api#<issue>` در بدنه درخواست کشش.
5. **ثبت در دفترکل XP:** پس از عبور موفق از **دروازه‌های چهارگانه بدون استثنای ci-actions@v2** و ادغام کد، امتیاز مشارکت به صورت تغییرناپذیر در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت می‌گردد.

| خزانه حاکمیتی | مصنوع مرجع / نقش سازمانی |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/security-http3-api/FORENSIC_DOSSIER.md` و `catalog/index-40-repos.json` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/security-http3-api.symbols.json` (نمایه نمادهای AST و یال‌های شعاع انفجار) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/repos.json` و `topology/agents-guides/security-http3-api.GEMINI.md` |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | ورک‌فلوهای قابل استفاده مجدد `@v2` برای حاکمیت، Auto-CI، امنیت و گیت مشخصات هوش مصنوعی |
| [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) | رجیستری مرکزی `Task-UID` و انتساب **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** |
| [`WORLD-OF-METARANG/sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) | صادرکننده JWT در **احراز هویت یکپارچه تونل زمان (SSO)** و سرویس‌های بالادست mTLS دومرحله‌ای |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | مشخصات معماری اجرایی و رجیستری رسانه‌های بصری اکوسیستم |

---

<!-- METARANG-GOV-GRAPH:START -->
## گراف زندهٔ حاکمیت، توپولوژی میان‌مخزنی و گوگل‌شیت مرکزی

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **نقش رسمی و لایهٔ معماری:** `security-http3-api` · `security` / `devops-cybersecurity` (`ci_profile: golang`) — HTTP/3 QUIC-only TLS 1.3 & dual-hop mTLS zero-trust edge gateway policy | درگاه امنیتی HTTP/3 QUIC، TLS 1.3 و mTLS دوسطحی بدون اعتماد متارنگ
- **مسیر تحویل GOV-STAGE-11:** مسیر استاندارد `PR -> main` با گیت‌های حاکمیتی (`dokploy_stage_enabled: false`)
- **مخزن‌های صفحهٔ کنترل حاکمیت:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [قانون اساسی زنده `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **تأمین‌کنندگان بالادستی:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions)
- **مصرف‌کنندگان پایین‌دستی (همتایان `LOCKSTEP`):** ندارد (گره مستقل یا صفحهٔ کنترل)
- **الگوریتم‌های ثبت‌شدهٔ هسته (`GOV-ALGO-10`):** [`ALG-SEC-04`](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/scripts/validate_http3_security.py#L7-L34) (validate_policy_dict) · [رجیستری مرکزی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **گوگل‌شیت مرکزی ۱۰ تبه (لینک‌های مستقیم عمومی با سطح Commenter):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
