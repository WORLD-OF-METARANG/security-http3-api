# AI Agent Engineering Guide — `WORLD-OF-METARANG/security-http3-api`

This repository is part of the 39-repository **WORLD-OF-METARANG** hyperscale open-source mesh (`100M+` concurrent user architecture). Machine-readable specifications reside in `metarang.dna.json`.

## 1. Architectural Identity & Criticality
- **Layer / Group:** `edge` / `DevOps & Security`
- **Criticality Tier:** `tier-1-core-runtime`
- **Deployment Plane:** `http3-quic-mtls-gateway`

## 2. Pre-Merge Atomic Refactor Guards
- **Atomic Lock Peers:** `ci-actions`
- **Zero-Override Transport Invariants:** QUIC/HTTP/3-only (`h3` over UDP 443), strict TLS 1.3, dual-hop mTLS (`require_and_verify`), zero 0-RTT early data (`allow_0rtt` strictly forbidden), and no plaintext/TCP fallback.
- **Governance Rule:** Every Pull Request MUST link an active `WORLD-OF-METARANG/task-hub` Issue (`METARANG-HUB-META`), include a valid `Citizen-ID`, check DCO/License boxes, and pass `ci-actions@v2` Zero-Override Security Gates.

## 3. Mandatory Verification Commands
- `python scripts/validate_http3_security.py`
- `pytest`
