<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 0fdeea572e9f -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / security-http3-api" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/security-http3-api" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Caddyfile (HTTP/3 QUIC), JSON Security Policy" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ru-RU" />
</div>

![Версия аудита](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Готовность 40 репозиториев](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 операционных потоков](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Официальные языки (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **Архитектурная роль (`devops-cybersecurity` · `REPO-025`):** Спецификация API-шлюза HTTP/3 + QUIC + TLS 1.3 + двухшагового mTLS без исключений (Zero-Override), усиленная эталонная конфигурация Caddy (`configs/Caddyfile.h3-strict`), декларативная политика безопасности (`policies/http3-zero-override-policy.json`) и автоматизированный аудитор соответствия на Python (`scripts/validate_http3_security.py`).
<!-- METARANG-7LANG-HEADER-END -->

# Метавселенная Метаранг / `security-http3-api` (`REPO-025`)

**Устойчивый к атакам MitM периметр безопасности API на базе HTTP/3 + QUIC + TLS 1.3 + двухшагового mTLS** для открытой экосистемы из 40 репозиториев **Метавселенная Метаранг** (архитектура для `100M+` одновременных пользователей).

---

## 1. Архитектурная роль и 4D-таксономия управления

Репозиторий `WORLD-OF-METARANG/security-http3-api` (`REPO-025`, операционный псевдоним `REPO-019`, лицензия `AGPL-3.0-only`) определяет и непрерывно проверяет строгий транспортный периметр и взаимную аутентификацию, защищающие внешний вход API в сервисы **Метавселенная Метаранг**. Внешние клиенты ОБЯЗАНЫ использовать исключительно **HTTP/3 (RFC 9114)** поверх **QUIC v1 (RFC 9000)** на порту `udp/443`, устанавливать **QUIC-TLS (RFC 9001)** с жёсткой фиксацией **TLS 1.3 (RFC 8446)** и отключёнными ранними данными **0-RTT** (`allow_0rtt false`), а также предъявлять короткоживущий клиентский сертификат (`<=90d`), проверяемый через **периметровый mTLS** (`mode require_and_verify`) по выделенным клиентским выпускающим ЦС.

После завершения публичного соединения QUIC/TLS 1.3 и добавления защитных заголовков (`Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, удаление `Server`) шлюз Caddy открывает второе независимое соединение **двухшагового mTLS (Hop-2)** по приватной подсети к `api-backend.internal` (`10.20.0.20:8443`). Поскольку mTLS доказывает владение ключом рабочей нагрузки, но не заменяет авторизацию пользователя, внутренние сервисы отдельно проверяют токены **OAuth 2.1 JWT**, выпущенные через **Единый вход «Туннель времени» (SSO)** (`sso-core`), с закреплёнными асимметричными алгоритмами (`ES256`, `ES384`, `RS256`) и заголовком `Idempotency-Key` для изменяющих запросов. Публичные порты `tcp/80` и `tcp/443` строго запрещены, чтобы сетевые помехи приводили к безопасному отказу (fail-closed), а не к скрытому понижению протокола. Конфиденциальность обеспечивается пошагово (hop-by-hop): корректный TLS/mTLS защищает от пассивного перехвата, поддельного Wi-Fi и активного MitM, но не защищает скомпрометированные конечные узлы, украденные учётные данные или скомпрометированные ЦС.

| Измерение управления | Подтверждённое значение (Ground-Truth) | Источник доказательств |
| :--- | :--- | :--- |
| **ID и имя репозитория** | `REPO-025` (операционный псевдоним `REPO-019`) · `WORLD-OF-METARANG/security-http3-api` | `audit-engine/catalog/index-40-repos.json` |
| **Измерение 1 — Научная ветвь** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Измерение 2 — Плоскость исполнения** | `Edge-Worker` (`http3-quic-mtls-gateway`) | `catalog/index-40-repos.json` |
| **Измерение 3 — Уровень критичности** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Измерение 4 — Версия аудита и готовность** | `AUDIT-v2026.12.19-R3` · индекс готовности **`78%`** | Базовая линия `audit-engine` |
| **Базовый коммит SHA (`main`)** | `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` | `git rev-parse origin/main` |
| **Лицензия и владелец** | `AGPL-3.0-only` · Глобальный CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Объём репозитория** | **19** файлов (вкл. **3** бинарника `.pyc`) · **183** LOC исходников/workflow/Caddyfile (**226** всего LOC кода) | AST- и Git-сканирование |
| **Индексированные символы (`code-graph`)** | **4** индексированных символа (1 workflow + 3 функции Python) | Снимок `code-graph` |
| **Автоматизированные тесты** | **1** тестовый файл (`43` LOC, **3** теста `pytest`) | `tests/test_http3_security_policy.py` |
| **Партнёры атомарной блокировки** | `ci-actions`, `core-microservices`, `sso-core` | Межрепозиторный граф |

---

## 2. Межрепозиторная архитектура и операционные потоки

Каждый Pull Request, изменяющий эталонный Caddyfile или JSON-политику безопасности, проходит через **Четыре обязательных шлюза ci-actions@v2** до распространения изменений на партнёров атомарной блокировки (`ci-actions`, `core-microservices` и **Единый вход «Туннель времени» (SSO)** `sso-core`).

### 2.1 Граф межрепозиторной топологии и радиуса поражения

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

### 2.2 Последовательность двухшагового mTLS и предмерджевой проверки политики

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

**Рёбра радиуса поражения (`code-graph`):** `security-http3-api` -> `ci-actions` (`enforces_zero_override_http3_policy_gate`), `core-microservices` (`protects_upstream_api_ingress_with_dual_mtls`), `sso-core` (`enforces_oauth2_jwt_es256_es384_rs256`); мониторинг со стороны `audit-engine` (`tracks_readiness_and_policy_compliance`).

---

## 3. Анатомия кодовой базы и полная таблица экспортируемых символов

Все исходные модули, YAML-воркфлоу и артефакты политик в `origin/main` (`d2f0fbb3e6d3`) проиндексированы в `code-graph/snapshots/repos/security-http3-api.symbols.json`. Аудитор соответствия использует исключительно стандартную библиотеку Python 3.12+ (`json`, `re`, `sys`, `pathlib`) без внешних runtime-зависимостей.

| Путь к файлу | Строк (LOC) | Тип | Экспортируемые символы и роль в политике |
| :--- | :---: | :--- | :--- |
| `scripts/validate_http3_security.py` | 87 LOC | `python` | `validate_policy_dict(policy)` (L7), `validate_caddyfile_text(text)` (L37), `run_repository_audit(repo_root)` (L60) |
| `scripts/__init__.py` | 0 LOC | `python` | Маркер Python-пакета для импорта модулей и тестов |
| `configs/Caddyfile.h3-strict` | 36 LOC | `config_or_script` | Усиленный эталон Caddy v2 для строгого H3 и двухшагового mTLS (`udp/443`, `tls1.3`, `allow_0rtt false`) |
| `policies/http3-zero-override-policy.json` | 35 строк | `json_policy` | Декларативная политика (`METARANG-HTTP3-ZERO-OVERRIDE`, схема `2.2.0`, `zero_override: true`) |
| `tests/test_http3_security_policy.py` | 43 LOC | `pytest` | 3 теста: `test_canonical_repository_http3_zero_override_audit_passes`, `test_validator_rejects_0rtt_tls12_and_missing_mtls`, `test_policy_validator_blocks_override_bypass` |
| `.github/workflows/metarang-core.yml` | 60 LOC | `workflow` | `MetaRang Unified Governance & CI` (вызывающий workflow `ci-actions@v2`) |
| `metarang.dna.json` | 65 строк | `metadata` | Манифест DNA репозитория (расхождение таксономии зафиксировано в `SEC-H3-04`) |
| `requirements.txt` | 2 строки | `packaging` | Декларирует отсутствие внешних runtime-зависимостей (аудитор только на stdlib) |

- **`validate_policy_dict(policy)`:** Проверяет `organization == "WORLD-OF-METARANG"`, `zero_override: true`, `allow_bypass: false`, `required_alpn == ["h3"]`, фиксацию `tls1.3`, `allow_0rtt_early_data: false`, запрет TCP 80/443, `require_and_verify` на границе, `backend_upstream_mtls: true` и `max_leaf_validity_days <= 90`.
- **`validate_caddyfile_text(text)`:** Отклоняет `allow_0rtt true`, устаревшие `tls1.0/1.1/1.2` и директивы `h1`/`h2`, требуя `allow_0rtt false`, `protocols tls1.3 tls1.3`, `protocols h3`, `mode require_and_verify`, `tls_client_auth` и `tls_trusted_ca_certs`.
- **`run_repository_audit(repo_root)`:** Проверяет оба файла `policies/http3-zero-override-policy.json` и `configs/Caddyfile.h3-strict`, завершая процесс с кодом `1` при любом нарушении.

---

## 4. Матрица проверки политики HTTP/3 Zero-Override и двухшагового mTLS

| Свойство контракта | Обязательное значение | Обоснование безопасности |
| :--- | :--- | :--- |
| `policy_id` / `schema_version` | `METARANG-HTTP3-ZERO-OVERRIDE` / `2.2.0` | Неизменяемая базовая политика под контролем `audit-engine` |
| `zero_override` / `allow_bypass` | `true` / `false` | Исключает разовые обходы и экстренное понижение протокола |
| `required_alpn` / `listen_protocol` | `["h3"]` / `udp/443` | Чистый HTTP/3 (RFC 9114) поверх QUIC (RFC 9000); запрет TCP 80 и TCP 443 |
| `min_tls_version` .. `max_tls_version` | `tls1.3` .. `tls1.3` | Принудительное использование AEAD-шифров и прямой секретности (RFC 8446 / RFC 9001) |
| `allow_0rtt_early_data` | `false` | Исключает replay-атаки QUIC 0-RTT на изменяющие маршруты API |
| `edge_client_auth_mode` | `require_and_verify` | Отклоняет неаутентифицированных клиентов уже на этапе QUIC-рукопожатия |
| `per_client_dedicated_issuing_ca` | `true` | Обеспечивает мгновенный отзыв одного клиента без затрагивания остальных |
| `backend_upstream_mtls` | `true` | Обязывает использовать Hop-2 mTLS (`tls_client_auth` + `tls_trusted_ca_certs`) |
| `max_leaf_validity_days` | `<= 90` | Короткоживущие X.509-сертификаты ограничивают окно компрометации ключа |
| `token_requirements` | OAuth 2.1 JWT (`ES256`, `ES384`, `RS256`) + `Idempotency-Key` | Разделяет транспортную идентификацию и авторизацию прав пользователя, защищая мутации |

### Усиленный эталонный Caddyfile (`configs/Caddyfile.h3-strict`)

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

### Программный вызов валидатора

```python
from pathlib import Path
from scripts.validate_http3_security import run_repository_audit

errors = run_repository_audit(Path("."))
if errors:
    raise SystemExit("\n".join(errors))
print("HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).")
```

---

## 5. Точные команды установки, аудита политики и тестирования

Требуется **Python 3.12+** (ноль внешних runtime-зависимостей) и `pytest` для запуска тестов. Всегда задавайте `PYTHONDONTWRITEBYTECODE=1`, чтобы не создавать артефакты `.pyc`.

```bash
# 1. Клонирование и переход в репозиторий
git clone https://github.com/WORLD-OF-METARANG/security-http3-api.git
cd security-http3-api

# 2. Опциональное виртуальное окружение для pytest
python3 -m venv .venv && source .venv/bin/activate
pip install pytest==9.2.0

# 3. Запуск аудитора политики HTTP/3 и двухшагового mTLS
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py

# 4. Запуск полного набора тестов pytest (3 из 3 проверок)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/

# 5. Опциональная проверка синтаксиса Caddy v2 на узлах шлюза
caddy validate --config configs/Caddyfile.h3-strict --adapter caddyfile
```

Ожидаемый вывод: `HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).`, затем `3 passed`.

---

## 6. Матрица путей PKI, сетевых портов и конфигурации времени выполнения

Промышленные развёртывания строго изолируют публичную веб-PKI, клиентские якоря доверия mTLS и внутреннюю PKI бэкенда. Закрытые ключи сервисов ОБЯЗАНЫ монтироваться в режиме только для чтения с правами `0600` и НИКОГДА не попадать в систему контроля версий.

| Компонент / Артефакт | Точный путь или сокет | Операционный и криптографический контракт |
| :--- | :--- | :--- |
| **Публичный сертификат и ключ API** | `/etc/metarang-pki/public/fullchain.pem` · `/etc/metarang-pki/public/privkey.pem` | Доверенная публичная цепочка для `DNS:api.metarang.com` (`serverAuth`, ECDSA P-256) |
| **Пул доверия клиентов на границе** | `/etc/metarang-pki/client-trust/client-trust-bundle.pem` | Одобренные выделенные клиентские ЦС (`CA:true, pathlen:0`) для `require_and_verify` |
| **Upstream mTLS шлюза** | `/etc/metarang-pki/gateway/gateway-client.crt` · `/etc/metarang-pki/gateway/gateway-client.key` | Сертификат Hop-2 (`clientAuth`, срок `<=90d`) для аутентификации Caddy перед бэкендом |
| **Внутренний корневой ЦС бэкенда** | `/etc/metarang-pki/internal/backend-root-ca.crt` | Приватный якорь доверия для проверки цепочки бэкенда (без `insecure_skip_verify`) |
| **Публичный входной сокет** | `udp/443` (`bind udp/0.0.0.0`, `https://api.metarang.com:443`) | Исключительный слушатель QUIC/HTTP/3; `admin off`, `auto_https disable_redirects` |
| **Запрещённые публичные порты** | `tcp/80`, `tcp/443` | Блокируются облачным и хостовым брандмауэром для исключения TCP/plaintext-даунгрейда |
| **Приватный upstream бэкенда** | `https://10.20.0.20:8443` (`tls_server_name api-backend.internal`) | Приватный бэкенд, проверяющий mTLS шлюза и OAuth 2.1 JWT (`ES256`/`ES384`/`RS256`) |

**Протокол экстренного отзыва клиента:** Стандартные файловые пулы доверия Caddy не обращаются автоматически к CRL/OCSP при каждом рукопожатии. Поэтому каждый клиент получает короткоживущие сертификаты (`<=90d`, целевой срок `<=30d`) от собственного выделенного выпускающего ЦС; экстренный отзыв выполняется атомарной заменой `/etc/metarang-pki/client-trust/client-trust-bundle.pem` без этого ЦС, валидацией, перезагрузкой Caddy и негативной проверкой рукопожатия.

---

## 7. Управление через Четыре обязательных шлюза `ci-actions@v2` и активные находки аудита

`.github/workflows/metarang-core.yml` применяет **Четыре обязательных шлюза ci-actions@v2** из `WORLD-OF-METARANG/ci-actions@v2` с явной передачей секретов (`GEMINI_API_KEY`, полный запрет `secrets: inherit`):

1. **`governance` (`reusable-pr-governance.yml@v2`):** Проверяет Conventional Commits, подпись DCO (`git commit -s`), валидный `Citizen-ID`, связанную задачу `task-hub` и лицензию `AGPL-3.0-only`.
2. **`auto-ci` (`reusable-auto-ci.yml@v2`):** Запускает валидатор Python, тесты `pytest`, проверки JSON-схем и строгий контроль переводов строк `LF`.
3. **`security-gate` (`reusable-security-gate.yml@v2`):** Выполняет Gitleaks, Semgrep SAST, Trivy, проверку фиксации 40-символьных Commit SHA для сторонних Actions и запрещает встроенные аннотации обхода сканеров.
4. **`ai-spec-gate` (`reusable-ai-spec-gate.yml@v2`, `needs: [governance, security-gate]`):** Последовательно сверяет изменения со спецификациями `task-hub` и запускает начисление XP.

### Активные находки форензик-аудита (`AUDIT-v2026.12.19-R3` · Готовность `78%`)

| ID находки | Критичность | Расположение | Подтверждённое наблюдение аудита | Целевой `Task-UID` |
| :--- | :---: | :--- | :--- | :--- |
| **`SEC-H3-01`** | **HIGH** | `scripts/validate_http3_security.py:7-34` | `validate_policy_dict()` не проверяет `token_requirements` (`require_oauth2_jwt`, `allowed_jwt_algs`, `require_idempotency_key_on_mutations`) и `per_client_dedicated_issuing_ca`, позволяя слабым алгоритмам JWT (`none`/`HS256`) тихо проходить CI. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-02`** | **HIGH** | `scripts/validate_http3_security.py:37-57` | `validate_caddyfile_text()` применяет регулярные выражения без удаления `#`-комментариев, пропускает проверки `admin off`, `auto_https disable_redirects`, `bind udp/0.0.0.0`, HSTS и `tls_server_name` и допускает `max_leaf_validity_days <= 0`. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-03`** | **MEDIUM** | `scripts/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | 3 скомпилированных байт-код файла Python 3.14 (`.pyc`) закоммичены в `origin/main` из-за отсутствия `.gitignore`. | `MR-H3-02-CLEAN-PYC-AND-PIN` (P0) |
| **`SEC-H3-04`** | **MEDIUM** | `requirements.txt`, `metarang.dna.json` | Отсутствует фиксация версии тестовой зависимости; `metarang.dna.json` противоречит `AGENTS.md`/`audit-engine` (`tier-2-domain-service` и `stateless_execution: false` против `Tier-0-Constitutional` и `http3-quic-mtls-gateway`). | `MR-H3-03-DNA-METADATA-SYNC` (P1) |
| **`SEC-H3-05`** | **MEDIUM** | `configs/Caddyfile.h3-strict:29` | Жёстко задан единственный внутренний IP `https://10.20.0.20:8443`, отсутствуют CI-проверка `caddy validate` и негативные тесты для `protocols h1 h2` и `max_leaf_validity_days > 90`. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |
| **`PERF-H3-01`** | **MEDIUM** | `configs/Caddyfile.h3-strict` | Единственный статический upstream не имеет пула балансировки, активных mTLS health-проб, тюнинга UDP-буферов и rate-limiting по клиентским сертификатам для масштаба `100M+`. | `MR-H3-05-HYPERSCALE-UPSTREAM` (P2) |
| **`TEST-H3-01`** | **MEDIUM** | `tests/test_http3_security_policy.py` | Всего 3 теста `pytest`; необходимо >=15 негативных проверок для даунгрейда протоколов, закомментированных директив, границ срока сертификатов, подмены алгоритма JWT и pinning корневого ЦС upstream. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |

---

## 8. Процесс Issue-First в `task-hub`, учёт XP и ссылки на хранилища управления

Прямые пуши в `main` заблокированы. Каждое изменение следует единому процессу экосистемы **Метавселенная Метаранг**:

1. **Приём задачи:** Получите утверждённый `Task-UID` в [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) со связанной подзадачей репозитория.
2. **Ветвление и проверка:** Создайте ветку от `main`, сохраняйте окончания строк `LF`, не добавляйте встроенные исключения сканеров и пройдите `PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`.
3. **Двуязычная передача задачи:** Оформите документацию изменений в `docs/tasks/<TASK-UID>/README.md` (английский + персидский).
4. **Подпись DCO и PR:** Коммитьте с `git commit -s`, укажите `Task-UID`, `Citizen-ID` и `Closes WORLD-OF-METARANG/security-http3-api#<issue>`.
5. **Фиксация XP:** После прохождения всех проверок **Четыре обязательных шлюза ci-actions@v2** и слияния вклад неизменно фиксируется в **Реестр опыта XP и международного резюме**.

| Хранилище управления | Авторитетный артефакт / Роль |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/security-http3-api/FORENSIC_DOSSIER.md` и `catalog/index-40-repos.json` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/security-http3-api.symbols.json` (индекс символов AST и рёбра радиуса поражения) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/repos.json` и `topology/agents-guides/security-http3-api.GEMINI.md` |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | Переиспользуемые workflow `@v2` для Governance, Auto-CI, Security и AI Spec Gate |
| [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) | Центральный реестр `Task-UID` и **Реестр опыта XP и международного резюме** |
| [`WORLD-OF-METARANG/sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) | Эмитент OAuth 2.1 JWT (**Единый вход «Туннель времени» (SSO)**) и upstream API бэкенды с двухшаговым mTLS |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | Исполнительные архитектурные спецификации и реестр визуальных медиа экосистемы |

---

<!-- METARANG-GOV-GRAPH:START -->
## Живой граф управления, межрепозиторной топологии и Master Sheet

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Каноническая роль и слой:** `security-http3-api` · `security` / `devops-cybersecurity` (`ci_profile: golang`) — HTTP/3 QUIC-only TLS 1.3 & dual-hop mTLS zero-trust edge gateway policy | درگاه امنیتی HTTP/3 QUIC، TLS 1.3 و mTLS دوسطحی بدون اعتماد متارنگ
- **Маршрут доставки GOV-STAGE-11:** Стандартный защищённый `PR -> main` (`dokploy_stage_enabled: false`)
- **Репозитории плоскости управления:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Живая Конституция `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Поставщики вверх по потоку (Upstream):** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions)
- **Потребители вниз по потоку (`LOCKSTEP`):** Нет (независимый узел)
- **Каталогизированные алгоритмы ядра (`GOV-ALGO-10`):** [`ALG-SEC-04`](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/scripts/validate_http3_security.py#L7-L34) (validate_policy_dict) · [Центральный реестр](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Единая таблица Master Google Sheet (10 вкладок, публичные ссылки):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
