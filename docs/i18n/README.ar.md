<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 0fdeea572e9f -->
<div dir="rtl" lang="ar-SA" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / security-http3-api" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/security-http3-api" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Caddyfile (HTTP/3 QUIC), JSON Security Policy" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ar-SA" />

![إصدار التدقيق](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![جاهزية ٤٠ مستودعاً](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![٨ تدفقات تشغيلية](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**اللغات الرسمية (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **الدور المعماري (`devops-cybersecurity` · `REPO-025`):** المواصفة المرجعية لبوابة API بلا استثناء (Zero-Override) عبر HTTP/3 + QUIC + TLS 1.3 + mTLS ثنائي القفزات، وتكوين Caddy المحصَّن (`configs/Caddyfile.h3-strict`)، والسياسة الأمنية المقروءة آلياً (`policies/http3-zero-override-policy.json`)، والمدقق الآلي بلغة بايثون (`scripts/validate_http3_security.py`).
<!-- METARANG-7LANG-HEADER-END -->

# عالم متارنغ (ميتافيرس الألوان) / `security-http3-api` (`REPO-025`)

**محيط أمان واجهات برمجة التطبيقات المقاوم لهجمات الوسيط (MitM) عبر HTTP/3 + QUIC + TLS 1.3 + mTLS ثنائي القفزات** لمنظومة **عالم متارنغ (ميتافيرس الألوان)** مفتوحة المصدر المكوَّنة من ٤٠ مستودعاً (بنية فائقة التوسع لأكثر من `100M+` مواطن متزامن).

---

## ١. الدور المعماري وجدول التصنيف الحوكمي رباعي الأبعاد (4D Taxonomy)

يُعرِّف المستودع `WORLD-OF-METARANG/security-http3-api` (`REPO-025`، المعرف التشغيلي البديل `REPO-019`، رخصة `AGPL-3.0-only`) ويدقق باستمرار محيط النقل بلا استثناء والمصادقة المتبادلة الذي يحمي حركة دخول API الخارجية إلى شبكة خدمات **عالم متارنغ (ميتافيرس الألوان)**. يُلزَم العملاء الخارجيون بالتفاوض حصرياً عبر **HTTP/3 (RFC 9114)** فوق **QUIC v1 (RFC 9000)** على المنفذ `udp/443`، وتأسيس **QUIC-TLS (RFC 9001)** مقفلاً بصرامة على **TLS 1.3 (RFC 8446)** مع **تعطيل بيانات 0-RTT المبكرة** (`allow_0rtt false`)، وتقديم شهادة عميل طرفية قصيرة الأجل (`<=90d`) يتم التحقق منها عبر **mTLS على الحافة** (`mode require_and_verify`) مقابل جهات إصدار مخصصة لكل عميل.

بعد إنهاء اتصال QUIC/TLS 1.3 العام وحقن ترويسات الأمان (`Strict-Transport-Security` و`X-Content-Type-Options: nosniff` وإزالة `Server`)، تفتح بوابة Caddy اتصال **mTLS ثانياً مستقلاً (Hop-2)** عبر الشبكة الفرعية الخاصة إلى `api-backend.internal` (`10.20.0.20:8443`). ونظراً لأن mTLS يثبت حيازة المفتاح وهوية الحمل التشغيلي وليس صلاحيات المستخدم، تتحقق الخدمات الخلفية بشكل مستقل من رموز **OAuth 2.1 JWT** الصادرة عن **بوابة الدخول الموحد نفق الزمن (SSO)** (`sso-core`) باستخدام خوارزميات غير متماثلة مثبتة (`ES256`، `ES384`، `RS256`) إلى جانب ترويسة `Idempotency-Key` في عمليات التعديل. يُحظر فتح منافذ `tcp/80` و`tcp/443` العامة حظراً تاماً بحيث يؤدي أي تداخل شبكي إلى فشل آمن (Fail-Closed) بدلاً من التراجع الصامت. السرية تعمل قفزة بقفزة: يحبط التحقق الصحيح من TLS/mTLS التنصت السلبي وشبكات Wi-Fi الخبيثة وانتحال MitM النشط، لكنه لا يحمي نقاط النهاية المخترقة أو بيانات الاعتماد المسروقة أو جهات التصديق المخترقة.

| بُعد الحوكمة | القيمة المعتمدة من الشيفرة المصدرية (Ground-Truth) | مصدر الدليل |
| :--- | :--- | :--- |
| **معرف المستودع والاسم** | `REPO-025` (المعرف التشغيلي `REPO-019`) · `WORLD-OF-METARANG/security-http3-api` | `audit-engine/catalog/index-40-repos.json` |
| **البُعد ١ — الفرع العلمي** | `devops-cybersecurity` (عمليات التطوير والأمن السيبراني) | `catalog/index-40-repos.json` |
| **البُعد ٢ — مستوى التنفيذ** | `Edge-Worker` (`http3-quic-mtls-gateway`) | `catalog/index-40-repos.json` |
| **البُعد ٣ — مستوى الحرجية** | `Tier-0-Constitutional` (طبقة دستورية عليا) | `catalog/index-40-repos.json` |
| **البُعد ٤ — إصدار التدقيق والجاهزية** | `AUDIT-v2026.12.19-R3` · درجة الجاهزية **`78%`** | خط الأساس `audit-engine` |
| **بصمة الإيداع الأساسي (`main`)** | `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` | `git rev-parse origin/main` |
| **الرخصة والملكية** | `AGPL-3.0-only` · المالك العام `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **البصمة المصدرية للمستودع** | **19** ملفاً متتبعاً (تشمل **3** ثنائيات `.pyc`) · **183** سطر مصدر/سير عمل/Caddyfile (**226** إجمالي أسطر الشيفرة) | فحص AST وشجرة Git |
| **الرموز المفهرسة (`code-graph`)** | **4** رموز مفهرسة (سير عمل واحد + ٣ دوال بايثون) | لقطة `code-graph` |
| **حزمة الاختبارات الآلية** | **1** ملف اختبار (`43` سطراً، **3** حالات `pytest`) | `tests/test_http3_security_policy.py` |
| **أقران القفل الذري** | `ci-actions`, `core-microservices`, `sso-core` | شبكة الاعتماديات البينية |

---

## ٢. البنية المعمارية العابرة للمستودعات والتدفقات التشغيلية

يخضع كل طلب سحب (PR) يعدّل ملف Caddyfile المرجعي أو سياسة أمان JSON للتدقيق عبر **بوابات الجودة والأمان الأربع ci-actions@v2** قبل انتشار أي تغيير إلى أقران القفل الذري (`ci-actions` و`core-microservices` و**بوابة الدخول الموحد نفق الزمن (SSO)** في `sso-core`).

### ٢.١ مخطط الطوبولوجيا العابرة للمستودعات ونطاق التأثير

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

### ٢.٢ تسلسل تنفيذ mTLS ثنائي القفزات وبوابة السياسة قبل الدمج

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

**روابط نطاق التأثير (`code-graph`):** يرتبط `security-http3-api` بكل من `ci-actions` (`enforces_zero_override_http3_policy_gate`) و`core-microservices` (`protects_upstream_api_ingress_with_dual_mtls`) و`sso-core` (`enforces_oauth2_jwt_es256_es384_rs256`)، ويُراقَب بواسطة `audit-engine` (`tracks_readiness_and_policy_compliance`).

---

## ٣. تشريح الشيفرة المصدرية والجدول الكامل للرموز المُصدَّرة

تُفهرَس جميع الملفات التشغيلية وسير العمل والسياسات على الفرع `origin/main` (`d2f0fbb3e6d3`) في `code-graph/snapshots/repos/security-http3-api.symbols.json`. يعتمد مدقق الامتثال حصرياً على المكتبة القياسية في Python 3.12+ (`json`، `re`، `sys`، `pathlib`) دون أي اعتماديات خارجية وقت التشغيل.

| مسار الملف | الأسطر (LOC) | النوع | الرموز المُصدَّرة ودور السياسة |
| :--- | :---: | :--- | :--- |
| `scripts/validate_http3_security.py` | 87 سطراً | `python` | `validate_policy_dict(policy)` (L7)، `validate_caddyfile_text(text)` (L37)، `run_repository_audit(repo_root)` (L60) |
| `scripts/__init__.py` | 0 سطر | `python` | علامة حزمة بايثون لتمكين استيراد الوحدات والاختبارات |
| `configs/Caddyfile.h3-strict` | 36 سطراً | `config_or_script` | تكوين Caddy v2 المرجعي المحصَّن لـ H3 الحصري وmTLS ثنائي القفزات (`udp/443`، `tls1.3`، `allow_0rtt false`) |
| `policies/http3-zero-override-policy.json` | 35 سطراً | `json_policy` | السياسة التصريحية المعتمدة (`METARANG-HTTP3-ZERO-OVERRIDE`، المخطط `2.2.0`، `zero_override: true`) |
| `tests/test_http3_security_policy.py` | 43 سطراً | `pytest` | ٣ اختبارات: `test_canonical_repository_http3_zero_override_audit_passes`، `test_validator_rejects_0rtt_tls12_and_missing_mtls`، `test_policy_validator_blocks_override_bypass` |
| `.github/workflows/metarang-core.yml` | 60 سطراً | `workflow` | `MetaRang Unified Governance & CI` (مستدعي سير عمل `ci-actions@v2`) |
| `metarang.dna.json` | 65 سطراً | `metadata` | بيان DNA الآلي للمستودع (انحراف التصنيف مُتتبَّع ضمن `SEC-H3-04`) |
| `requirements.txt` | سطران | `packaging` | يصرّح بانعدام الاعتماديات الخارجية وقت التشغيل (مدقق مكتبة قياسية فقط) |

- **`validate_policy_dict(policy)`:** يفرض `organization == "WORLD-OF-METARANG"` و`zero_override: true` و`allow_bypass: false` و`required_alpn == ["h3"]` وتثبيت `tls1.3` و`allow_0rtt_early_data: false` وحظر TCP 80/443 ووضع `require_and_verify` على الحافة و`backend_upstream_mtls: true` و`max_leaf_validity_days <= 90`.
- **`validate_caddyfile_text(text)`:** يرفض `allow_0rtt true` وإصدارات `tls1.0/1.1/1.2` وتوجيهات التراجع `h1`/`h2` مع اشتراط `allow_0rtt false` و`protocols tls1.3 tls1.3` و`protocols h3` و`mode require_and_verify` و`tls_client_auth` و`tls_trusted_ca_certs`.
- **`run_repository_audit(repo_root)`:** يدقق كلاً من `policies/http3-zero-override-policy.json` و`configs/Caddyfile.h3-strict` ويعيد رمز الخروج `1` عند أي مخالفة.

---

## ٤. مصفوفة التحقق من سياسة HTTP/3 بلا استثناء وmTLS ثنائي القفزات

| خاصية العقد | القيمة الإلزامية | المبرر الأمني |
| :--- | :--- | :--- |
| `policy_id` / `schema_version` | `METARANG-HTTP3-ZERO-OVERRIDE` / `2.2.0` | خط أساس غير قابل للتعديل يُراقَب عبر `audit-engine` |
| `zero_override` / `allow_bypass` | `true` / `false` | يمنع الاستثناءات المرتجلة أو أعلام التراجع الطارئ للبروتوكول |
| `required_alpn` / `listen_protocol` | `["h3"]` / `udp/443` | HTTP/3 خالص (RFC 9114) فوق QUIC (RFC 9000)؛ حظر TCP 80 وTCP 443 |
| `min_tls_version` .. `max_tls_version` | `tls1.3` .. `tls1.3` | يفرض تشفير AEAD والسرية الأمامية وفق RFC 8446 / RFC 9001 |
| `allow_0rtt_early_data` | `false` | يمنع هجمات إعادة الإرسال (Replay) عبر QUIC 0-RTT على مسارات التعديل |
| `edge_client_auth_mode` | `require_and_verify` | يرفض العملاء غير المصادق عليهم أثناء مصافحة QUIC على الحافة |
| `per_client_dedicated_issuing_ca` | `true` | يتيح الإلغاء الفوري لعميل واحد دون التأثير على العملاء الآخرين |
| `backend_upstream_mtls` | `true` | يفرض القفزة الثانية من mTLS (`tls_client_auth` + `tls_trusted_ca_certs`) |
| `max_leaf_validity_days` | `<= 90` | تقيد الشهادات الطرفية قصيرة الأجل نافذة التعرض عند اختراق المفتاح |
| `token_requirements` | OAuth 2.1 JWT (`ES256`, `ES384`, `RS256`) + `Idempotency-Key` | يفصل هوية الحمل التشغيلي عن تفويض المستخدم والنطاق ويضمن عدم تكرار التعديلات |

### ملف Caddyfile المرجعي المحصَّن (`configs/Caddyfile.h3-strict`)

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

### الاستدعاء البرمجي لمدقق السياسة

```python
from pathlib import Path
from scripts.validate_http3_security import run_repository_audit

errors = run_repository_audit(Path("."))
if errors:
    raise SystemExit("\n".join(errors))
print("HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).")
```

---

## ٥. أوامر التثبيت وتدقيق السياسة والاختبار الدقيقة

يتطلب محرك الامتثال **Python 3.12+** (دون أي اعتماديات خارجية وقت التشغيل) وأداة `pytest` لتشغيل حزمة الاختبارات. احرص دائماً على تعيين `PYTHONDONTWRITEBYTECODE=1` لمنع توليد ملفات `.pyc`.

```bash
# ١. استنساخ المستودع والدخول إلى المجلد
git clone https://github.com/WORLD-OF-METARANG/security-http3-api.git
cd security-http3-api

# ٢. بيئة افتراضية اختيارية لتثبيت pytest
python3 -m venv .venv && source .venv/bin/activate
pip install pytest==9.2.0

# ٣. تشغيل مدقق سياسة HTTP/3 وmTLS ثنائي القفزات
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py

# ٤. تشغيل حزمة اختبارات pytest الكاملة (٣ من ٣ حالات)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/

# ٥. تحقق اختياري من صحة بناء جملة Caddy v2 على مضيفي البوابة
caddy validate --config configs/Caddyfile.h3-strict --adapter caddyfile
```

المخرج المتوقع: `HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).` متبوعاً بالنتيجة `3 passed`.

---

## ٦. مصفوفة مسارات PKI ومنافذ الشبكة وتكوين وقت التشغيل

تفرض عمليات النشر الإنتاجية فصلاً صارماً بين البنية التحتية للمفاتيح العامة للويب (PKI)، ومراسي الثقة الخاصة بـ mTLS لكل عميل، وPKI الداخلية للخلفية. يجب تحميل المفاتيح الخاصة بصلاحيات المالك فقط (`0600`) للقراءة فقط وعدم إيداعها أبداً في التحكم بالإصدارات.

| المكوّن / الأداة | المسار الدقيق أو المنفذ الشبكي | المواصفة التشغيلية والتشفيرية |
| :--- | :--- | :--- |
| **شهادة ومفتاح API العام** | `/etc/metarang-pki/public/fullchain.pem` · `/etc/metarang-pki/public/privkey.pem` | شهادة طرفية وسلسلة من جهة تصديق عامة لـ `DNS:api.metarang.com` (`serverAuth`، ECDSA P-256) |
| **حزمة ثقة عملاء الحافة** | `/etc/metarang-pki/client-trust/client-trust-bundle.pem` | شهادات جهات الإصدار المعتمدة المخصصة لكل عميل (`CA:true, pathlen:0`) لوضع `require_and_verify` |
| **شهادة ومفتاح mTLS للبوابة** | `/etc/metarang-pki/gateway/gateway-client.crt` · `/etc/metarang-pki/gateway/gateway-client.key` | شهادة القفزة الثانية (`clientAuth`، صلاحية `<=90d`) لمصادقة Caddy أمام الخلفية الخاصة |
| **المرجع الجذري الداخلي للخلفية** | `/etc/metarang-pki/internal/backend-root-ca.crt` | مرساة ثقة خاصة لتثبيت سلسلة خادم الخلفية (دون `insecure_skip_verify`) |
| **مقبس الدخول العام** | `udp/443` (`bind udp/0.0.0.0`, `https://api.metarang.com:443`) | مستمع QUIC/HTTP/3 حصري مع `admin off` و`auto_https disable_redirects` |
| **المنافذ العامة المحظورة** | `tcp/80`, `tcp/443` | محجوبة على مستوى جدار الحماية السحابي والمضيف لمنع مسارات التراجع عبر TCP أو النص الصريح |
| **الخادم الخلفي الخاص** | `https://10.20.0.20:8443` (`tls_server_name api-backend.internal`) | خادم الشبكة الفرعية الخاصة الذي يتحقق من mTLS للبوابة وOAuth 2.1 JWT (`ES256`/`ES384`/`RS256`) |

**بروتوكول الإلغاء الطارئ للعميل:** لا تستعلم تجمعات الثقة الملفية القياسية في Caddy تلقائياً من خوادم CRL/OCSP في كل مصافحة. لذا يحصل كل عميل على شهادات طرفية قصيرة الأجل (`<=90d`، والموصى به `<=30d`) تحت جهة إصدار مخصصة له؛ ويتم الإلغاء الطارئ عبر الاستبدال الذري لملف `/etc/metarang-pki/client-trust/client-trust-bundle.pem` بعد حذف جهة إصدار ذلك العميل، ثم التحقق من التكوين وإعادة تحميل Caddy وإجراء فحص مصافحة سلبي لتأكيد الرفض الفوري قبل بلوغ `api-backend.internal`.

---

## ٧. حوكمة بوابات الجودة والأمان الأربع `ci-actions@v2` وملاحظات التدقيق الجنائي النشطة

يفرض الملف `.github/workflows/metarang-core.yml` **بوابات الجودة والأمان الأربع ci-actions@v2** بتمرير صريح للأسرار (`GEMINI_API_KEY` مع منع `secrets: inherit` منعاً باتاً):

1. **`governance` (`reusable-pr-governance.yml@v2`):** يتحقق من عناوين Conventional Commits وتوقيع DCO (`git commit -s`) ومعرف `Citizen-ID` صالح وربط التذكرة في `task-hub` وترخيص `AGPL-3.0-only`.
2. **`auto-ci` (`reusable-auto-ci.yml@v2`):** يشغّل مدقق بايثون وتأكيدات `pytest` وفحوصات مخطط JSON ونهايات الأسطر الصارمة `LF`.
3. **`security-gate` (`reusable-security-gate.yml@v2`):** ينفّذ فحوصات Gitleaks وSemgrep SAST وTrivy وتثبيت بصمات SHA من ٤٠ محرفاً لإجراءات الطرف الثالث، ويحظر أي تعليقات مضمّنة لتجاوز الماسحات الأمنية.
4. **`ai-spec-gate` (`reusable-ai-spec-gate.yml@v2`, `needs: [governance, security-gate]`):** يدقق المخرجات بالتسلسل مقابل مواصفات `task-hub` ويطلق تسجيل نقاط XP عند الدمج.

### نتائج التدقيق الجنائي النشطة (`AUDIT-v2026.12.19-R3` · الجاهزية `78%`)

| معرف النتيجة | الخطورة | الموقع | الملاحظة الجنائية الموثَّقة | المهمة المستهدفة (`Task-UID`) |
| :--- | :---: | :--- | :--- | :--- |
| **`SEC-H3-01`** | **HIGH** | `scripts/validate_http3_security.py:7-34` | تتجاوز الدالة `validate_policy_dict()` فحص `token_requirements` (`require_oauth2_jwt`، `allowed_jwt_algs`، `require_idempotency_key_on_mutations`) و`per_client_dedicated_issuing_ca`، مما يسمح بمرور خوارزميات JWT الضعيفة (`none`/`HS256`) بصمت. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-02`** | **HIGH** | `scripts/validate_http3_security.py:37-57` | تشغّل `validate_caddyfile_text()` تعبيرات نمطية دون إزالة تعليقات `#`، وتغفل فحوصات `admin off` و`auto_https disable_redirects` و`bind udp/0.0.0.0` وHSTS و`tls_server_name`، وتسمح بقيم `max_leaf_validity_days <= 0`. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-03`** | **MEDIUM** | `scripts/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | ٣ ملفات بايت كود مترجمة لـ Python 3.14 (`.pyc`) مُودَعة في `origin/main` بسبب غياب ملف `.gitignore`. | `MR-H3-02-CLEAN-PYC-AND-PIN` (P0) |
| **`SEC-H3-04`** | **MEDIUM** | `requirements.txt`, `metarang.dna.json` | يغيب تثبيت إصدار اعتمادية الاختبار؛ ويتعارض `metarang.dna.json` مع `AGENTS.md`/`audit-engine` (`tier-2-domain-service` و`stateless_execution: false` مقابل `Tier-0-Constitutional` و`http3-quic-mtls-gateway`). | `MR-H3-03-DNA-METADATA-SYNC` (P1) |
| **`SEC-H3-05`** | **MEDIUM** | `configs/Caddyfile.h3-strict:29` | يثبّت عنوان IP داخلياً واحداً `https://10.20.0.20:8443` ويفتقر إلى تحقق `caddy validate` في CI والاختبارات السلبية لـ `protocols h1 h2` و`max_leaf_validity_days > 90`. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |
| **`PERF-H3-01`** | **MEDIUM** | `configs/Caddyfile.h3-strict` | يفتقر الخادم الخلفي الثابت الواحد إلى تجمع موازنة أحمال ومجسات صحة mTLS نشطة وضبط مخازن UDP وتقييد المعدل حسب شهادة العميل لنطاق `100M+`. | `MR-H3-05-HYPERSCALE-UPSTREAM` (P2) |
| **`TEST-H3-01`** | **MEDIUM** | `tests/test_http3_security_policy.py` | تضم ٣ حالات `pytest` فقط؛ تحتاج إلى >= ١٥ حالة سلبية تغطي تراجع البروتوكولات والتوجيهات المعلّقة وحدود الصلاحية والتلاعب بخوارزمية JWT وتثبيت CA الخلفي. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |

---

## ٨. سير العمل المرتكز على `task-hub` وتوثيق XP ومراجع خزائن الحوكمة

الدفع المباشر إلى `main` محظور. تتبع كل مساهمة سير العمل الموحَّد في **عالم متارنغ (ميتافيرس الألوان)**:

1. **استلام المهمة:** حجز `Task-UID` معتمد داخل [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) مرتبط بتذكرة فرعية في هذا المستودع.
2. **التفريع والتحقق:** التفريع من `main` والحفاظ على نهايات الأسطر `LF` وتجنّب أي استثناءات مضمّنة للماسحات واجتياز `PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`.
3. **التسليم ثنائي اللغة:** توثيق التغييرات في `docs/tasks/<TASK-UID>/README.md` (الإنجليزية + الفارسية).
4. **توقيع DCO وطلب السحب:** الإيداع عبر `git commit -s` مع تضمين `Task-UID` و`Citizen-ID` وعبارة `Closes WORLD-OF-METARANG/security-http3-api#<issue>`.
5. **تسجيل نقاط XP:** يؤدي اجتياز **بوابات الجودة والأمان الأربع ci-actions@v2** والدمج إلى توثيق رصيد المساهمة بشكل غير قابل للتغيير في **سجل نقاط الخبرة XP والسيرة الدولية**.

| خزينة الحوكمة | المرجع المعتمد / الدور |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/security-http3-api/FORENSIC_DOSSIER.md` و`catalog/index-40-repos.json` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/security-http3-api.symbols.json` (فهرس رموز AST وروابط نطاق التأثير) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/repos.json` و`topology/agents-guides/security-http3-api.GEMINI.md` |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | سير عمل `@v2` القابل لإعادة الاستخدام للحوكمة والاختبار الآلي والأمان وبوابة المواصفات الذكية |
| [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) | السجل المركزي لـ `Task-UID` وتوثيق **سجل نقاط الخبرة XP والسيرة الدولية** |
| [`WORLD-OF-METARANG/sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) | مُصدِر رموز OAuth 2.1 JWT في **بوابة الدخول الموحد نفق الزمن (SSO)** والخدمات الخلفية لـ mTLS ثنائي القفزات |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | المواصفات المعمارية التنفيذية وسجل الوسائط البصرية للمنظومة |

---

<!-- METARANG-GOV-GRAPH:START -->
## مخطط الحوكمة الحي وطوبولوجيا المستودعات وجدول البيانات المركزي

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **الدور المعماري والطبقة:** `security-http3-api` · `security` / `devops-cybersecurity` (`ci_profile: golang`) — HTTP/3 QUIC-only TLS 1.3 & dual-hop mTLS zero-trust edge gateway policy | درگاه امنیتی HTTP/3 QUIC، TLS 1.3 و mTLS دوسطحی بدون اعتماد متارنگ
- **مسار التسليم GOV-STAGE-11:** مسار قياسي محكوم بالبوابات `PR -> main` (`dokploy_stage_enabled: false`)
- **مستودعات مستوى التحكم الحوكمي:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [الدستور الحي `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **المزودون الأعلى (Upstream):** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions)
- **المستهلكون الأدنى (أقران `LOCKSTEP`):** لا يوجد (عقدة مستقلة أو مستوى تحكم)
- **الخوارزميات الأساسية المسجلة (`GOV-ALGO-10`):** [`ALG-SEC-04`](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/scripts/validate_http3_security.py#L7-L34) (validate_policy_dict) · [السجل المركزي](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **جدول Google المركزي ذو 10 علامات تبويب (روابط مباشرة للتعليق):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
