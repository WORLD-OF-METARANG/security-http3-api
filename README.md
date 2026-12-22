<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 0fdeea572e9f -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / security-http3-api" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/security-http3-api" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Caddyfile (HTTP/3 QUIC), JSON Security Policy" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (`devops-cybersecurity` · `REPO-025`):** Zero-Override HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS API Gateway specification, hardened Caddy reference (`configs/Caddyfile.h3-strict`), declarative security policy (`policies/http3-zero-override-policy.json`), and automated Python compliance auditor (`scripts/validate_http3_security.py`).
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `security-http3-api` (`REPO-025`)

**MitM-Resistant HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS API Security Perimeter** for the 40-repository **WORLD-OF-METARANG** ecosystem (`100M+` concurrent citizen architecture).

---

## 1. Architectural Role & 4D Governance Taxonomy

`WORLD-OF-METARANG/security-http3-api` (`REPO-025`, operational alias `REPO-019`, `AGPL-3.0-only`) defines and audits the Zero-Override transport and mutual-authentication perimeter guarding external API ingress into **WORLD-OF-METARANG**. Public clients MUST negotiate **HTTP/3 (RFC 9114)** over **QUIC v1 (RFC 9000)** on `udp/443`, establish **QUIC-TLS (RFC 9001)** strictly pinned to **TLS 1.3 (RFC 8446)** with **0-RTT disabled** (`allow_0rtt false`), and present a short-lived client leaf certificate (`<=90d`) verified via **edge mTLS** (`mode require_and_verify`) against per-client dedicated issuing CAs.

After terminating public QUIC/TLS 1.3 and injecting `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, and stripping `Server`, Caddy initiates an independent **Hop-2 mTLS** connection over the private subnet to `api-backend.internal` (`10.20.0.20:8443`). Because mTLS proves workload key possession rather than user authorization, upstream services independently validate **OAuth 2.1 JWT** tokens issued by **Time-Tunnel SSO** (`sso-core`) using pinned asymmetric algorithms (`ES256`, `ES384`, `RS256`) plus `Idempotency-Key` headers on mutations. Public `tcp/80` and `tcp/443` listeners are forbidden so network interference fails closed instead of downgrading silently. Confidentiality is hop-by-hop: correct TLS/mTLS defeats passive interception, rogue Wi-Fi, and active MitM spoofing, but does not protect compromised endpoints, stolen live credentials, or compromised CAs.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-025` (Operational alias `REPO-019`) · `WORLD-OF-METARANG/security-http3-api` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Edge-Worker` (`http3-quic-mtls-gateway`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`78%`** Readiness Score | `audit-engine` baseline |
| **Baseline Commit SHA (`main`)** | `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **19** files (incl. **3** `.pyc` binaries) · **183** source/workflow/Caddyfile LOC (**226** total code LOC) | AST & git tree scan |
| **Indexed Symbols (`code-graph`)** | **4** indexed symbols (1 workflow + 3 Python functions) | `code-graph` snapshot |
| **Automated Test Suite** | **1** test file (`43` LOC, **3** pytest cases) | `tests/test_http3_security_policy.py` |
| **Atomic-Lock Peers** | `ci-actions`, `core-microservices`, `sso-core` | Cross-repo dependency mesh |

---

## 2. Cross-Repository Architecture & Operational Flows

Every pull request modifying the reference Caddyfile or JSON security policy is audited through the four **Zero-Override CI Gates** before propagating across atomic-lock peers (`ci-actions`, `core-microservices`, and **Time-Tunnel SSO** `sso-core`).

### 2.1 Cross-Repository Topology & Blast-Radius Graph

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

### 2.2 Dual-Hop mTLS & Pre-Merge Policy Gate Sequence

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

**Blast-Radius Edges (`code-graph`):** `security-http3-api` -> `ci-actions` (`enforces_zero_override_http3_policy_gate`), `core-microservices` (`protects_upstream_api_ingress_with_dual_mtls`), `sso-core` (`enforces_oauth2_jwt_es256_es384_rs256`); monitored by `audit-engine` (`tracks_readiness_and_policy_compliance`).

---

## 3. Codebase Anatomy & Complete Exported Symbols

All production sources, workflows, and policy artifacts on `origin/main` (`d2f0fbb3e6d3`) are indexed in `code-graph/snapshots/repos/security-http3-api.symbols.json`. The compliance auditor uses only the Python 3.12+ standard library (`json`, `re`, `sys`, `pathlib`) for zero runtime dependencies.

| File Path | LOC / Lines | Kind | Exported Symbols & Policy Role |
| :--- | :---: | :--- | :--- |
| `scripts/validate_http3_security.py` | 87 LOC | `python` | `validate_policy_dict(policy)` (L7), `validate_caddyfile_text(text)` (L37), `run_repository_audit(repo_root)` (L60) |
| `scripts/__init__.py` | 0 LOC | `python` | Package marker enabling test/module imports |
| `configs/Caddyfile.h3-strict` | 36 LOC | `config_or_script` | Hardened Caddy v2 H3-only + dual-hop mTLS reference (`udp/443`, `tls1.3`, `allow_0rtt false`) |
| `policies/http3-zero-override-policy.json` | 35 lines | `json_policy` | Declarative baseline (`METARANG-HTTP3-ZERO-OVERRIDE`, schema `2.2.0`, `zero_override: true`) |
| `tests/test_http3_security_policy.py` | 43 LOC | `pytest` | 3 tests: `test_canonical_repository_http3_zero_override_audit_passes`, `test_validator_rejects_0rtt_tls12_and_missing_mtls`, `test_policy_validator_blocks_override_bypass` |
| `.github/workflows/metarang-core.yml` | 60 LOC | `workflow` | `MetaRang Unified Governance & CI` (`ci-actions@v2` caller) |
| `metarang.dna.json` | 65 lines | `metadata` | Repository DNA manifest (taxonomy drift tracked under `SEC-H3-04`) |
| `requirements.txt` | 2 lines | `packaging` | Zero external runtime dependencies; stdlib-only security auditor |

- **`validate_policy_dict(policy)`:** Enforces `organization == "WORLD-OF-METARANG"`, `zero_override: true`, `allow_bypass: false`, `required_alpn == ["h3"]`, `tls1.3` pinning, `allow_0rtt_early_data: false`, forbidden TCP 80/443, `require_and_verify` edge mTLS, `backend_upstream_mtls: true`, and `max_leaf_validity_days <= 90`.
- **`validate_caddyfile_text(text)`:** Rejects `allow_0rtt true`, legacy `tls1.0/1.1/1.2`, and `h1`/`h2` directives while requiring `allow_0rtt false`, `protocols tls1.3 tls1.3`, `protocols h3`, `mode require_and_verify`, `tls_client_auth`, and `tls_trusted_ca_certs`.
- **`run_repository_audit(repo_root)`:** Audits both `policies/http3-zero-override-policy.json` and `configs/Caddyfile.h3-strict`, returning exit code `1` on any violation.

---

## 4. HTTP/3 Zero-Override Policy & Dual-Hop mTLS Verification Matrix

| Contract Property | Enforced Value | Security Rationale |
| :--- | :--- | :--- |
| `policy_id` / `schema_version` | `METARANG-HTTP3-ZERO-OVERRIDE` / `2.2.0` | Immutable baseline tracked by `audit-engine` |
| `zero_override` / `allow_bypass` | `true` / `false` | Prohibits ad-hoc waivers or emergency protocol downgrades |
| `required_alpn` / `listen_protocol` | `["h3"]` / `udp/443` | Pure RFC 9114 HTTP/3 over RFC 9000 QUIC; forbids TCP 80 & TCP 443 |
| `min_tls_version` .. `max_tls_version` | `tls1.3` .. `tls1.3` | Enforces RFC 8446 / RFC 9001 AEAD ciphers and forward secrecy |
| `allow_0rtt_early_data` | `false` | Eliminates QUIC 0-RTT replay attacks on mutating routes |
| `edge_client_auth_mode` | `require_and_verify` | Rejects unauthenticated clients during edge QUIC handshake |
| `per_client_dedicated_issuing_ca` | `true` | Allows instant single-client revocation without revoking peer workloads |
| `backend_upstream_mtls` | `true` | Enforces Hop-2 mTLS (`tls_client_auth` + `tls_trusted_ca_certs`) |
| `max_leaf_validity_days` | `<= 90` | Short-lived X.509 leaves bound key-compromise exposure |
| `token_requirements` | OAuth 2.1 JWT (`ES256`, `ES384`, `RS256`) + `Idempotency-Key` | Separates transport workload identity from user/scope authorization |

### Hardened Caddyfile Reference (`configs/Caddyfile.h3-strict`)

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

### Programmatic Validator Invocation

```python
from pathlib import Path
from scripts.validate_http3_security import run_repository_audit

errors = run_repository_audit(Path("."))
if errors:
    raise SystemExit("\n".join(errors))
print("HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).")
```

---

## 5. Exact Install, Policy Audit & Test Commands

Requires **Python 3.12+** (zero runtime dependencies) and `pytest` for running the test suite. Export `PYTHONDONTWRITEBYTECODE=1` to avoid generating `.pyc` files.

```bash
# 1. Clone and enter repository
git clone https://github.com/WORLD-OF-METARANG/security-http3-api.git
cd security-http3-api

# 2. Optional virtual environment for pytest
python3 -m venv .venv && source .venv/bin/activate
pip install pytest==9.2.0

# 3. Execute Zero-Override HTTP/3 & Dual-Hop mTLS policy audit
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py

# 4. Execute full pytest compliance suite (3/3 assertions)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/

# 5. Optional Caddy v2 syntax check on gateway hosts
caddy validate --config configs/Caddyfile.h3-strict --adapter caddyfile
```

Expected output: `HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).` followed by `3 passed`.

---

## 6. PKI Paths, Network Ports & Runtime Configuration Matrix

Production deployments isolate public-web PKI, per-client mTLS trust anchors, and internal backend PKI. Service private keys MUST use `0600` owner-only read-only mounts and NEVER enter source control.

| Component / Artifact | Exact Path or Socket | Operational & Cryptographic Contract |
| :--- | :--- | :--- |
| **Public API Cert & Key** | `/etc/metarang-pki/public/fullchain.pem` · `/etc/metarang-pki/public/privkey.pem` | Publicly trusted CA leaf+chain for `DNS:api.metarang.com` (`serverAuth`, ECDSA P-256) |
| **Edge Client Trust Bundle** | `/etc/metarang-pki/client-trust/client-trust-bundle.pem` | Approved per-client issuing CAs (`CA:true, pathlen:0`) for `require_and_verify` |
| **Gateway Upstream mTLS** | `/etc/metarang-pki/gateway/gateway-client.crt` · `/etc/metarang-pki/gateway/gateway-client.key` | Hop-2 `clientAuth` leaf (`<=90d`) authenticating Caddy to private backend |
| **Internal Backend Root CA** | `/etc/metarang-pki/internal/backend-root-ca.crt` | Private trust anchor pinning backend server chain (zero `insecure_skip_verify`) |
| **Public Ingress Socket** | `udp/443` (`bind udp/0.0.0.0`, `https://api.metarang.com:443`) | Exclusive QUIC/HTTP/3 edge listener; `admin off`, `auto_https disable_redirects` |
| **Forbidden Public Ports** | `tcp/80`, `tcp/443` | Blocked at cloud/host firewall to eliminate TCP/plaintext downgrade paths |
| **Private Backend Upstream** | `https://10.20.0.20:8443` (`tls_server_name api-backend.internal`) | Private subnet backend validating gateway mTLS + OAuth 2.1 JWT (`ES256`/`ES384`/`RS256`) |

**Emergency Client Revocation:** Standard Caddy file trust pools do not automatically query CRL/OCSP responders per handshake. Each client receives short-lived leaves (`<=90d`, target `<=30d`) under its own dedicated issuing CA; emergency revocation atomically replaces `/etc/metarang-pki/client-trust/client-trust-bundle.pem` without that issuer, validates, reloads Caddy, and confirms handshake rejection with a negative probe.

---

## 7. Zero-Override 4-Gate `ci-actions@v2` Governance & Active Forensic Audit Notes

`.github/workflows/metarang-core.yml` enforces the four **Zero-Override CI Gates** from `WORLD-OF-METARANG/ci-actions@v2` using explicit secret passing (`GEMINI_API_KEY`, zero `secrets: inherit`):

1. **`governance` (`reusable-pr-governance.yml@v2`):** Enforces Conventional Commits, `git commit -s` DCO sign-off, valid `Citizen-ID`, linked `task-hub` issue, and `AGPL-3.0-only` license checks.
2. **`auto-ci` (`reusable-auto-ci.yml@v2`):** Executes Python validation, pytest assertions, JSON schema checks, and strict LF line-ending validation.
3. **`security-gate` (`reusable-security-gate.yml@v2`):** Runs Gitleaks, Semgrep SAST, Trivy, 40-char Commit SHA pinning checks, and bans inline scanner-bypass annotations.
4. **`ai-spec-gate` (`reusable-ai-spec-gate.yml@v2`, `needs: [governance, security-gate]`):** Sequentially verifies deliverables against `task-hub` specs and triggers XP recording.

### Active Forensic Findings (`AUDIT-v2026.12.19-R3` · Readiness `78%`)

| Finding ID | Severity | Location | Verified Forensic Observation | Target Task-UID |
| :--- | :---: | :--- | :--- | :--- |
| **`SEC-H3-01`** | **HIGH** | `scripts/validate_http3_security.py:7-34` | `validate_policy_dict()` skips `token_requirements` (`require_oauth2_jwt`, `allowed_jwt_algs`, `require_idempotency_key_on_mutations`) and `per_client_dedicated_issuing_ca`, letting weak JWT algs (`none`/`HS256`) pass silently. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-02`** | **HIGH** | `scripts/validate_http3_security.py:37-57` | `validate_caddyfile_text()` runs regexes without stripping `#` comments, omits checks for `admin off`, `auto_https disable_redirects`, `bind udp/0.0.0.0`, HSTS, and `tls_server_name`, and permits `max_leaf_validity_days <= 0`. | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-03`** | **MEDIUM** | `scripts/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | 3 compiled Python 3.14 `.pyc` binaries are committed to `origin/main` due to missing `.gitignore`. | `MR-H3-02-CLEAN-PYC-AND-PIN` (P0) |
| **`SEC-H3-04`** | **MEDIUM** | `requirements.txt`, `metarang.dna.json` | Test dependency pinning is absent; `metarang.dna.json` contradicts `AGENTS.md`/`audit-engine` (`tier-2-domain-service` / `stateless_execution: false` vs `Tier-0-Constitutional` / `http3-quic-mtls-gateway`). | `MR-H3-03-DNA-METADATA-SYNC` (P1) |
| **`SEC-H3-05`** | **MEDIUM** | `configs/Caddyfile.h3-strict:29` | Hardcodes upstream IP `https://10.20.0.20:8443` and lacks CI `caddy validate` plus negative tests for `protocols h1 h2` and `max_leaf_validity_days > 90`. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |
| **`PERF-H3-01`** | **MEDIUM** | `configs/Caddyfile.h3-strict` | Single static upstream lacks load-balancing pool, active mTLS health probes, UDP buffer tuning, and per-client-cert rate limiting for 100M+ scale. | `MR-H3-05-HYPERSCALE-UPSTREAM` (P2) |
| **`TEST-H3-01`** | **MEDIUM** | `tests/test_http3_security_policy.py` | Only 3 pytest cases; needs >=15 negative-path assertions covering downgrades, commented directives, leaf bounds, JWT tampering, and upstream CA pinning. | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |

---

## 8. `task-hub` Issue-First Workflow, XP Attribution & Governance Vaults

Direct pushes to `main` are blocked. Every contribution follows the single-point-of-entry **WORLD-OF-METARANG** workflow:

1. **Issue Intake:** Claim an approved `Task-UID` in [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) linked to a repository sub-issue.
2. **Branch & Verify:** Branch from `main`, preserve `LF` endings, avoid inline scanner suppressions, and pass `PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`.
3. **Bilingual Handoff:** Document changes in `docs/tasks/<TASK-UID>/README.md` (English + Persian).
4. **DCO Sign-Off & PR:** Commit with `git commit -s`, include `Task-UID`, `Citizen-ID`, and `Closes WORLD-OF-METARANG/security-http3-api#<issue>`.
5. **XP Recording:** Passing all four **Zero-Override CI Gates** and merging records verified contribution credit in the **XP Equity Ledger**.

| Governance Vault | Authoritative Artifact / Role |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/security-http3-api/FORENSIC_DOSSIER.md` & `catalog/index-40-repos.json` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/security-http3-api.symbols.json` (AST symbol index & blast-radius edges) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/repos.json` & `topology/agents-guides/security-http3-api.GEMINI.md` |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | `@v2` reusable Zero-Override Governance, Auto-CI, Security, and AI Spec workflows |
| [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) | Central `Task-UID` registry and **XP Equity Ledger** attribution |
| [`WORLD-OF-METARANG/sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) | **Time-Tunnel SSO** OAuth 2.1 JWT issuer and upstream dual-hop mTLS API backends |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | Executive architecture specs and ecosystem visual media registry |

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance, Cross-Repo Topology & Master Sheet Graph

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Canonical Role & Layer:** `security-http3-api` · `security` / `devops-cybersecurity` (`ci_profile: golang`) — HTTP/3 QUIC-only TLS 1.3 & dual-hop mTLS zero-trust edge gateway policy | درگاه امنیتی HTTP/3 QUIC، TLS 1.3 و mTLS دوسطحی بدون اعتماد متارنگ
- **GOV-STAGE-11 Delivery Route:** Direct governance-gated `PR -> main` (`dokploy_stage_enabled: false`)
- **Governance Control Plane:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Living Constitution `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Upstream Providers:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions)
- **Downstream Consumers (`LOCKSTEP` Peers):** None (independent leaf/control-plane node)
- **Cataloged Core Algorithms (`GOV-ALGO-10`):** [`ALG-SEC-04`](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/scripts/validate_http3_security.py#L7-L34) (validate_policy_dict) · [Central Registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Live 10-Tab Master Google Sheet (Public Commenter Deep-Links):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
