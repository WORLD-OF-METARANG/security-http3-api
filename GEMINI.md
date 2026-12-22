# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/security-http3-api` · `REPO-025`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/devops-cybersecurity/security-http3-api/FORENSIC_DOSSIER.md`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/security-http3-api` (`REPO-025` / operational alias `REPO-019`) · License `AGPL-3.0-only`
- **Science Branch:** `devops-cybersecurity`
- **Execution Plane:** `Edge-Worker` (`http3-quic-mtls-gateway`)
- **Criticality Tier:** `Tier-0-Constitutional` (`78%` Audit Readiness Score)
- **Source Footprint:** `19` tracked files, `183` source/workflow LOC (`226` total code LOC), `1` test file(s) (`3` test cases), **`4` indexed symbols**.
- **Atomic-Lock Peers:** `ci-actions`, `core-microservices`, `sso-core`.

## 2. Ground-Truth Module Boundaries & Active Security Alerts
- **`.github/workflows/metarang-core.yml` (`60` LOC, `workflow`):** `MetaRang Unified Governance & CI`
- **`configs/Caddyfile.h3-strict` (`36` LOC, `config_or_script`):** `Caddyfile.h3-strict`
- **`scripts/__init__.py` (`0` LOC, `python`):** declarative
- **`scripts/validate_http3_security.py` (`87` LOC, `python`):** `validate_policy_dict`, `validate_caddyfile_text`, `run_repository_audit`

### Active Forensic Alerts (`AUDIT-v2026.12.19-R3`)
- **`SEC-H3-01` (HIGH)** — `scripts/validate_http3_security.py:7-34`: `validate_policy_dict()` never checks `token_requirements` (`require_oauth2_jwt`, `allowed_jwt_algs`, `require_idempotency_key_on_mutations`) or `mtls_requirements.per_client_dedicated_issuing_ca`, allowing weak JWT algorithms (`none`/`HS256`) to pass CI silently.
- **`SEC-H3-02` (HIGH)** — `scripts/validate_http3_security.py:37-57`: `validate_caddyfile_text()` runs raw regexes without stripping `#` comments (commented directives could satisfy checks), omits checks for `admin off`, `auto_https disable_redirects`, `bind udp/0.0.0.0`, `Strict-Transport-Security`, and `tls_server_name`, and allows `max_leaf_validity_days <= 0`.
- **`SEC-H3-03` (MEDIUM)** — `scripts/__pycache__/*.pyc & tests/__pycache__/*.pyc`: 3 compiled Python 3.14 `.pyc` bytecode binaries are committed to `origin/main` because `.gitignore` is absent.
- **`SEC-H3-04` (MEDIUM)** — `requirements.txt & metarang.dna.json`: `requirements.txt` has unpinned bare `pytest`; `metarang.dna.json` contradicts `AGENTS.md` and `audit-engine` (`tier-2-domain-service` / `stateless_execution: false` vs `Tier-0-Constitutional` / `http3-quic-mtls-gateway`).

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/security-http3-api#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  python3 scripts/validate_http3_security.py && PYTHONPATH=. pytest -v tests/
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/security-http3-api.symbols.json` and call `get_repo_evidence_pack("security-http3-api")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.3.0`)
- **Preflight CLI:** `python3 ../task-hub/scripts/metarang_preflight.py --repos security-http3-api --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": ["security-http3-api"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.3.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** `ci-actions` · **Downstream `LOCKSTEP` Consumers:** None
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-SEC-04` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `pytest -v tests/`
- **Master Google Sheet (10 Live Commenter Tabs):** [Discussions_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [Repo_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [Issues_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [Dashboard_Summary](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [Repo_Readmes_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [Org_Audit_Snapshots](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [Contributors_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [Forensic_Bugs_Tracker](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [Historical_Tasks_Catalog](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [Core_Algorithms_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
