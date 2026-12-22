<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 0fdeea572e9f -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / security-http3-api" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/security-http3-api" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Caddyfile (HTTP/3 QUIC), JSON Security Policy" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="tr-TR" />
</div>

![Denetim Sürümü](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40 Depo Hazırlığı](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operasyonel Akış](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Resmi Diller (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **Mimari Rol (`devops-cybersecurity` · `REPO-025`):** Sıfır İstisna (Zero-Override) HTTP/3 + QUIC + TLS 1.3 + Çift Atlamalı mTLS API Ağ Geçidi şartnamesi, sıkılaştırılmış Caddy referansı (`configs/Caddyfile.h3-strict`), bildirimsel güvenlik politikası (`policies/http3-zero-override-policy.json`) ve otomatik Python uyumluluk denetleyicisi (`scripts/validate_http3_security.py`).
<!-- METARANG-7LANG-HEADER-END -->

# Metarang Açık Kaynak Metaverse / `security-http3-api` (`REPO-025`)

40 depolu **Metarang Açık Kaynak Metaverse** ekosistemi (`100M+` eşzamanlı vatandaş mimarisi) için **MitM Saldırılarına Dayanıklı HTTP/3 + QUIC + TLS 1.3 + Çift Atlamalı mTLS API Güvenlik Çevresi**.

---

## 1. Mimari Rol ve 4D Yönetişim Taksonomisi

`WORLD-OF-METARANG/security-http3-api` (`REPO-025`, operasyonel takma ad `REPO-019`, `AGPL-3.0-only`), **Metarang Açık Kaynak Metaverse** dış API girişini koruyan sıfır istisnalı aktarım ve karşılıklı kimlik doğrulama çevresini tanımlar ve sürekli denetler. Genel istemciler yalnızca `udp/443` üzerinde **QUIC v1 (RFC 9000)** üzerinden **HTTP/3 (RFC 9114)** müzakere etmek, **0-RTT erken verisi kapalı** (`allow_0rtt false`) olacak şekilde kesinlikle **TLS 1.3 (RFC 8446)** sürümüne sabitlenmiş **QUIC-TLS (RFC 9001)** kurmak ve istemci başına ayrılmış özel veren CA'lara karşı **uç mTLS** (`mode require_and_verify`) ile doğrulanan kısa ömürlü bir istemci yaprak sertifikası (`<=90d`) sunmak ZORUNDADIR.

Genel QUIC/TLS 1.3 sonlandırıldıktan ve sıkılaştırılmış başlıklar (`Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Server` başlığının kaldırılması) eklendikten sonra Caddy, özel alt ağ üzerinden `api-backend.internal` (`10.20.0.20:8443`) hedefine bağımsız ikinci bir **Hop-2 mTLS** bağlantısı açar. mTLS kullanıcı yetkilendirmesi yerine iş yükü anahtar sahipliğini kanıtladığından, yukarı akış servisleri **Zaman Tüneli Tekli Oturum Açma (SSO)** (`sso-core`) tarafından verilen **OAuth 2.1 JWT** belirteçlerini sabitlenmiş asimetrik algoritmalarla (`ES256`, `ES384`, `RS256`) ve değişiklik işlemlerinde `Idempotency-Key` başlığıyla bağımsız olarak doğrular. Genel `tcp/80` ve `tcp/443` dinleyicileri yasaktır; böylece ağ müdahalesi sessiz protokol düşürme yerine güvenli kapanma (fail-closed) üretir. Gizlilik atlama bazlıdır (hop-by-hop): doğru TLS/mTLS pasif dinlemeyi, sahte Wi-Fi'ı ve aktif MitM taklidini engeller ancak ele geçirilmiş uç noktaları, çalınmış aktif kimlik bilgilerini veya ele geçirilmiş CA'ları korumaz.

| Yönetişim Boyutu | Doğrulanmış Kaynak Kod Değeri (Ground-Truth) | Kanıt Kaynağı |
| :--- | :--- | :--- |
| **Depo Kimliği ve Adı** | `REPO-025` (Operasyonel takma ad `REPO-019`) · `WORLD-OF-METARANG/security-http3-api` | `audit-engine/catalog/index-40-repos.json` |
| **Boyut 1 — Bilim Dalı** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Boyut 2 — Çalıştırma Düzlemi** | `Edge-Worker` (`http3-quic-mtls-gateway`) | `catalog/index-40-repos.json` |
| **Boyut 3 — Kritiklik Katmanı** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Boyut 4 — Denetim Sürümü ve Hazırlık** | `AUDIT-v2026.12.19-R3` · **`78%`** Hazırlık Puanı | `audit-engine` taban çizgisi |
| **Taban Commit SHA (`main`)** | `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` | `git rev-parse origin/main` |
| **Lisans ve Sahiplik** | `AGPL-3.0-only` · Küresel CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Depo Ayak İzi** | **19** izlenen dosya (**3** `.pyc` ikilisi dahil) · **183** kaynak/iş akışı/Caddyfile LOC (**226** toplam kod LOC) | AST ve git ağacı taraması |
| **Dizinlenmiş Semboller (`code-graph`)** | **4** dizinlenmiş sembol (1 iş akışı + 3 Python fonksiyonu) | `code-graph` anlık görüntüsü |
| **Otomatik Test Paketi** | **1** test dosyası (`43` LOC, **3** `pytest` senaryosu) | `tests/test_http3_security_policy.py` |
| **Atomik Kilit Eşleri** | `ci-actions`, `core-microservices`, `sso-core` | Depolar arası bağımlılık ağı |

---

## 2. Depolar Arası Mimari ve Operasyonel Akışlar

Referans Caddyfile veya JSON güvenlik politikasını değiştiren her Pull Request, atomik kilit eşlerine (`ci-actions`, `core-microservices` ve **Zaman Tüneli Tekli Oturum Açma (SSO)** `sso-core`) yayılmadan önce **ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı** denetiminden geçer.

### 2.1 Depolar Arası Topoloji ve Etki Yarıçapı Grafiği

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

### 2.2 Çift Atlamalı mTLS ve Birleştirme Öncesi Politika Kapısı Dizisi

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

**Etki Yarıçapı Kenarları (`code-graph`):** `security-http3-api` -> `ci-actions` (`enforces_zero_override_http3_policy_gate`), `core-microservices` (`protects_upstream_api_ingress_with_dual_mtls`), `sso-core` (`enforces_oauth2_jwt_es256_es384_rs256`); `audit-engine` tarafından izlenir (`tracks_readiness_and_policy_compliance`).

---

## 3. Kod Tabanı Anatomisi ve Tam Dışa Aktarılan Semboller

`origin/main` (`d2f0fbb3e6d3`) üzerindeki tüm üretim kaynakları, iş akışları ve politika çıktıları `code-graph/snapshots/repos/security-http3-api.symbols.json` dosyasında dizinlenmiştir. Uyumluluk denetleyicisi sıfır çalışma zamanı bağımlılığı için yalnızca Python 3.12+ standart kütüphanesini (`json`, `re`, `sys`, `pathlib`) kullanır.

| Dosya Yolu | Satır (LOC) | Tür | Dışa Aktarılan Semboller ve Politika Rolü |
| :--- | :---: | :--- | :--- |
| `scripts/validate_http3_security.py` | 87 LOC | `python` | `validate_policy_dict(policy)` (L7), `validate_caddyfile_text(text)` (L37), `run_repository_audit(repo_root)` (L60) |
| `scripts/__init__.py` | 0 LOC | `python` | Test ve modül içe aktarımını sağlayan paket işaretçisi |
| `configs/Caddyfile.h3-strict` | 36 LOC | `config_or_script` | Sıkılaştırılmış Caddy v2 H3-only + çift atlamalı mTLS referansı (`udp/443`, `tls1.3`, `allow_0rtt false`) |
| `policies/http3-zero-override-policy.json` | 35 satır | `json_policy` | Bildirimsel taban politikası (`METARANG-HTTP3-ZERO-OVERRIDE`, şema `2.2.0`, `zero_override: true`) |
| `tests/test_http3_security_policy.py` | 43 LOC | `pytest` | 3 test: `test_canonical_repository_http3_zero_override_audit_passes`, `test_validator_rejects_0rtt_tls12_and_missing_mtls`, `test_policy_validator_blocks_override_bypass` |
| `.github/workflows/metarang-core.yml` | 60 LOC | `workflow` | `MetaRang Unified Governance & CI` (`ci-actions@v2` çağırıcısı) |
| `metarang.dna.json` | 65 satır | `metadata` | Depo DNA bildirimi (taksonomi sapması `SEC-H3-04` altında izlenir) |
| `requirements.txt` | 2 satır | `packaging` | Sıfır dış çalışma zamanı bağımlılığı; yalnızca stdlib güvenlik denetleyicisi |

- **`validate_policy_dict(policy)`:** `organization == "WORLD-OF-METARANG"`, `zero_override: true`, `allow_bypass: false`, `required_alpn == ["h3"]`, `tls1.3` sabitlemesi, `allow_0rtt_early_data: false`, yasaklı TCP 80/443, uçta `require_and_verify`, `backend_upstream_mtls: true` ve `max_leaf_validity_days <= 90` kurallarını zorunlu kılar.
- **`validate_caddyfile_text(text)`:** `allow_0rtt true`, eski `tls1.0/1.1/1.2` ve `h1`/`h2` yönergelerini reddederken `allow_0rtt false`, `protocols tls1.3 tls1.3`, `protocols h3`, `mode require_and_verify`, `tls_client_auth` ve `tls_trusted_ca_certs` varlığını zorunlu tutar.
- **`run_repository_audit(repo_root)`:** Hem `policies/http3-zero-override-policy.json` hem de `configs/Caddyfile.h3-strict` dosyalarını denetler ve herhangi bir ihlalde çıkış kodu `1` döndürür.

---

## 4. HTTP/3 Sıfır İstisna Politikası ve Çift Atlamalı mTLS Doğrulama Matrisi

| Sözleşme Özelliği | Zorunlu Değer | Güvenlik Gerekçesi |
| :--- | :--- | :--- |
| `policy_id` / `schema_version` | `METARANG-HTTP3-ZERO-OVERRIDE` / `2.2.0` | `audit-engine` tarafından izlenen değişmez anayasal taban |
| `zero_override` / `allow_bypass` | `true` / `false` | Geçici muafiyetleri ve acil protokol düşürme bayraklarını yasaklar |
| `required_alpn` / `listen_protocol` | `["h3"]` / `udp/443` | RFC 9000 QUIC üzerinde saf RFC 9114 HTTP/3; TCP 80 ve TCP 443 yasak |
| `min_tls_version` .. `max_tls_version` | `tls1.3` .. `tls1.3` | RFC 8446 / RFC 9001 AEAD şifrelemeyi ve ileri gizliliği zorunlu kılar |
| `allow_0rtt_early_data` | `false` | Durum değiştiren rotalarda QUIC 0-RTT tekrar saldırılarını ortadan kaldırır |
| `edge_client_auth_mode` | `require_and_verify` | Kimliği doğrulanmamış istemcileri uç QUIC el sıkışmasında reddeder |
| `per_client_dedicated_issuing_ca` | `true` | Diğer iş yüklerini etkilemeden tek bir istemcinin anında iptalini sağlar |
| `backend_upstream_mtls` | `true` | Hop-2 mTLS (`tls_client_auth` + `tls_trusted_ca_certs`) zorunluluğu |
| `max_leaf_validity_days` | `<= 90` | Kısa ömürlü X.509 yaprakları anahtar sızıntısı risk penceresini sınırlar |
| `token_requirements` | OAuth 2.1 JWT (`ES256`, `ES384`, `RS256`) + `Idempotency-Key` | Aktarım kimliğini kullanıcı/kapsam yetkisinden ayırır ve değişikliklerde idempotency sağlar |

### Sıkılaştırılmış Caddyfile Referansı (`configs/Caddyfile.h3-strict`)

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

### Programatik Doğrulayıcı Çağrısı

```python
from pathlib import Path
from scripts.validate_http3_security import run_repository_audit

errors = run_repository_audit(Path("."))
if errors:
    raise SystemExit("\n".join(errors))
print("HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).")
```

---

## 5. Kesin Kurulum, Politika Denetimi ve Test Komutları

**Python 3.12+** (sıfır çalışma zamanı bağımlılığı) ve test paketi için `pytest` gerektirir. `.pyc` dosyaları oluşmaması için her zaman `PYTHONDONTWRITEBYTECODE=1` ayarlayın.

```bash
# 1. Depoyu klonlayın ve dizine girin
git clone https://github.com/WORLD-OF-METARANG/security-http3-api.git
cd security-http3-api

# 2. pytest için isteğe bağlı sanal ortam
python3 -m venv .venv && source .venv/bin/activate
pip install pytest==9.2.0

# 3. Sıfır İstisna HTTP/3 ve Çift Atlamalı mTLS politika denetimini çalıştırın
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py

# 4. Tam pytest uyumluluk paketini çalıştırın (3/3 doğrulama)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/

# 5. İsteğe bağlı: ağ geçidi sunucularında Caddy v2 sözdizimi doğrulaması
caddy validate --config configs/Caddyfile.h3-strict --adapter caddyfile
```

Beklenen çıktı: `HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).` ve ardından `3 passed`.

---

## 6. PKI Yolları, Ağ Portları ve Çalışma Zamanı Yapılandırma Matrisi

Üretim dağıtımları genel web PKI, istemci başına mTLS güven çapaları ve dahili arka uç PKI'sını kesin biçimde ayırır. Servis özel anahtarları yalnızca sahip okuma izinli (`0600`) salt okunur bağlamalar kullanmalı ve ASLA kaynak kontrolüne eklenmemelidir.

| Bileşen / Yapı | Tam Yol veya Soket | Operasyonel ve Kriptografik Sözleşme |
| :--- | :--- | :--- |
| **Genel API Sertifikası ve Anahtarı** | `/etc/metarang-pki/public/fullchain.pem` · `/etc/metarang-pki/public/privkey.pem` | `DNS:api.metarang.com` için genel güvenilir CA zinciri (`serverAuth`, ECDSA P-256) |
| **Uç İstemci Güven Paketi** | `/etc/metarang-pki/client-trust/client-trust-bundle.pem` | `require_and_verify` için onaylı istemci başına veren CA'lar (`CA:true, pathlen:0`) |
| **Ağ Geçidi Yukarı Akış mTLS** | `/etc/metarang-pki/gateway/gateway-client.crt` · `/etc/metarang-pki/gateway/gateway-client.key` | Caddy'yi özel arka uca doğrulayan Hop-2 `clientAuth` yaprağı (`<=90d`) |
| **Dahili Arka Uç Kök CA** | `/etc/metarang-pki/internal/backend-root-ca.crt` | Arka uç sunucu zincirini sabitleyen özel güven çapası (`insecure_skip_verify` yasak) |
| **Genel Giriş Soketi** | `udp/443` (`bind udp/0.0.0.0`, `https://api.metarang.com:443`) | Münhasır QUIC/HTTP/3 uç dinleyicisi; `admin off`, `auto_https disable_redirects` |
| **Yasaklı Genel Portlar** | `tcp/80`, `tcp/443` | TCP/düz metin düşürme yollarını engellemek için bulut ve ana bilgisayar güvenlik duvarında kapalı |
| **Özel Arka Uç Yukarı Akış** | `https://10.20.0.20:8443` (`tls_server_name api-backend.internal`) | Ağ geçidi mTLS + OAuth 2.1 JWT (`ES256`/`ES384`/`RS256`) doğrulayan özel alt ağ servisi |

**Acil İstemci İptal Protokolü:** Standart Caddy dosya güven havuzları her el sıkışmada CRL/OCSP sunucularını otomatik sorgulamaz. Bu nedenle her istemci kendi özel veren CA'sı altında kısa ömürlü yapraklar (`<=90d`, hedef `<=30d`) alır; acil iptal, ilgili CA çıkarılmış `/etc/metarang-pki/client-trust/client-trust-bundle.pem` dosyasının atomik olarak değiştirilmesi, yapılandırmanın doğrulanması, Caddy'nin yeniden yüklenmesi ve negatif el sıkışma testiyle anında reddin teyit edilmesiyle gerçekleştirilir.

---

## 7. `ci-actions@v2` Dörtlü Zorunlu Kalite Kapısı Yönetişimi ve Aktif Adli Denetim Notları

`.github/workflows/metarang-core.yml`, açık gizli anahtar aktarımıyla (`GEMINI_API_KEY`, sıfır `secrets: inherit`) `WORLD-OF-METARANG/ci-actions@v2` üzerinden **ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı** kontrollerini uygular:

1. **`governance` (`reusable-pr-governance.yml@v2`):** Conventional Commits, `git commit -s` DCO imzası, geçerli `Citizen-ID`, bağlı `task-hub` kaydı ve `AGPL-3.0-only` lisans kontrollerini zorunlu kılar.
2. **`auto-ci` (`reusable-auto-ci.yml@v2`):** Python doğrulamasını, `pytest` testlerini, JSON şema denetimlerini ve katı `LF` satır sonu doğrulamasını çalıştırır.
3. **`security-gate` (`reusable-security-gate.yml@v2`):** Gitleaks, Semgrep SAST, Trivy ve üçüncü taraf Action'lar için 40 karakterlik Commit SHA sabitlemesini çalıştırır; satır içi tarayıcı atlama açıklamalarını yasaklar.
4. **`ai-spec-gate` (`reusable-ai-spec-gate.yml@v2`, `needs: [governance, security-gate]`):** Çıktıları `task-hub` şartnamelerine göre sırayla doğrular ve birleştirme sonrası XP kaydını tetikler.

### Aktif Adli Denetim Bulguları (`AUDIT-v2026.12.19-R3` · Hazırlık `78%`)

| Bulgu ID | Önem | Konum | Doğrulanmış Adli Gözlem | Hedef `Task-UID` |
| :--- | :---: | :--- | :--- | :--- |
| **`SEC-H3-01`** | **HIGH** | `scripts/validate_http3_security.py:7-34` | `validate_policy_dict()`, `token_requirements` (`require_oauth2_jwt`, `allowed_jwt_algs`, `require_idempotency_key_on_mutations`) ve `per_client_dedicated_issuing_ca` alanlarını atlayarak zayıf JWT algoritmalarının (`none`/`HS256`) sessizce geçmesine yol açar. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-02`** | **HIGH** | `scripts/validate_http3_security.py:37-57` | `validate_caddyfile_text()`, `#` yorumlarını temizlemeden regex çalıştırır; `admin off`, `auto_https disable_redirects`, `bind udp/0.0.0.0`, HSTS ve `tls_server_name` kontrollerini atlar ve `max_leaf_validity_days <= 0` değerine izin verir. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-03`** | **MEDIUM** | `scripts/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | `.gitignore` eksikliği nedeniyle 3 derlenmiş Python 3.14 `.pyc` ikili dosyası `origin/main` dalına eklenmiştir. | `MR-H3-02-CLEAN-PYC-AND-PIN` (P0) |
| **`SEC-H3-04`** | **MEDIUM** | `requirements.txt`, `metarang.dna.json` | Test bağımlılığı sürüm sabitlemesi yoktur; `metarang.dna.json`, `AGENTS.md`/`audit-engine` ile çelişir (`tier-2-domain-service` / `stateless_execution: false` karşısında `Tier-0-Constitutional` / `http3-quic-mtls-gateway`). | `MR-H3-03-DNA-METADATA-SYNC` (P1) |
| **`SEC-H3-05`** | **MEDIUM** | `configs/Caddyfile.h3-strict:29` | Tek dahili yukarı akış IP'si `https://10.20.0.20:8443` sabit kodlanmıştır; CI `caddy validate` kontrolü ve `protocols h1 h2` ile `max_leaf_validity_days > 90` negatif testleri eksiktir. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |
| **`PERF-H3-01`** | **MEDIUM** | `configs/Caddyfile.h3-strict` | Tek statik yukarı akışta `100M+` ölçeği için gereken yük dengeleme havuzu, aktif mTLS sağlık probları, UDP tampon ayarı ve istemci sertifikası bazlı hız sınırlaması yoktur. | `MR-H3-05-HYPERSCALE-UPSTREAM` (P2) |
| **`TEST-H3-01`** | **MEDIUM** | `tests/test_http3_security_policy.py` | Yalnızca 3 `pytest` vakası mevcuttur; protokol düşürme, yorum satırı yönergeleri, yaprak süre sınırları, JWT müdahalesi ve yukarı akış CA sabitlemesini kapsayan >=15 negatif doğrulama gerekir. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |

---

## 8. `task-hub` Görev Öncelikli İş Akışı, XP Kaydı ve Yönetişim Kasaları

`main` dalına doğrudan push engellenmiştir. Her katkı tek giriş noktalı **Metarang Açık Kaynak Metaverse** iş akışını izler:

1. **Görev Alımı:** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) içinde onaylı bir `Task-UID` ve bağlı depo alt kaydını üstlenin.
2. **Dal ve Doğrulama:** `main` üzerinden dal açın, `LF` satır sonlarını koruyun, satır içi tarayıcı atlaması eklemeyin ve `PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/` testinden geçin.
3. **Çift Dilli Devir:** Değişiklikleri `docs/tasks/<TASK-UID>/README.md` (İngilizce + Farsça) dosyasında belgeleyin.
4. **DCO İmzası ve PR:** `git commit -s` ile commit atın; `Task-UID`, `Citizen-ID` ve `Closes WORLD-OF-METARANG/security-http3-api#<issue>` bilgilerini ekleyin.
5. **XP Kaydı:** Tüm **ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı** denetimlerinden geçip birleştirildiğinde katkı kredisi **XP Katkı Defteri ve Uluslararası Özgeçmiş** kayıtlarına değiştirilemez biçimde işlenir.

| Yönetişim Kasası | Yetkili Çıktı / Rol |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/security-http3-api/FORENSIC_DOSSIER.md` ve `catalog/index-40-repos.json` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/security-http3-api.symbols.json` (AST sembol dizini ve etki yarıçapı kenarları) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/repos.json` ve `topology/agents-guides/security-http3-api.GEMINI.md` |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | `@v2` yeniden kullanılabilir Governance, Auto-CI, Security ve AI Spec iş akışları |
| [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) | Merkezi `Task-UID` kayıt defteri ve **XP Katkı Defteri ve Uluslararası Özgeçmiş** |
| [`WORLD-OF-METARANG/sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) | **Zaman Tüneli Tekli Oturum Açma (SSO)** OAuth 2.1 JWT sağlayıcısı ve çift atlamalı mTLS arka uçları |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | Yönetici mimari şartnameleri ve ekosistem görsel medya kayıt defteri |

---

<!-- METARANG-GOV-GRAPH:START -->
## Canlı Yönetişim, Çapraz Depo Topolojisi ve Master Sheet Grafiği

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Resmî Rol ve Mimari Katman:** `security-http3-api` · `security` / `devops-cybersecurity` (`ci_profile: golang`) — HTTP/3 QUIC-only TLS 1.3 & dual-hop mTLS zero-trust edge gateway policy | درگاه امنیتی HTTP/3 QUIC، TLS 1.3 و mTLS دوسطحی بدون اعتماد متارنگ
- **GOV-STAGE-11 Teslimat Hattı:** Standart yönetişim kapılı `PR -> main` (`dokploy_stage_enabled: false`)
- **Yönetişim Kontrol Düzlemi Depoları:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Yaşayan Anayasa `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Üst Akış Sağlayıcılar:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions)
- **Alt Akış Tüketiciler (`LOCKSTEP` Eşleri):** Yok (bağımsız düğüm)
- **Kataloglanmış Çekirdek Algoritmalar (`GOV-ALGO-10`):** [`ALG-SEC-04`](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/scripts/validate_http3_security.py#L7-L34) (validate_policy_dict) · [Merkezî Kayıt Defteri](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Canlı 10 Sekmeli Master Google Sheet (Herkese Açık Yorumcu Bağlantıları):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
