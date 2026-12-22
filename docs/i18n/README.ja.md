<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 0fdeea572e9f -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / security-http3-api" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/security-http3-api" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Caddyfile (HTTP/3 QUIC), JSON Security Policy" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ja-JP" />
</div>

![監査バージョン](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40リポジトリ準備度](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8運用フロー](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**公式言語 (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **アーキテクチャ上の役割 (`devops-cybersecurity` · `REPO-025`):** ゼロオーバーライド HTTP/3 + QUIC + TLS 1.3 + デュアルホップ mTLS API ゲートウェイ仕様、堅牢化 Caddy リファレンス設定（`configs/Caddyfile.h3-strict`）、宣言型セキュリティポリシー（`policies/http3-zero-override-policy.json`）、および自動 Python コンプライアンス監査ツール（`scripts/validate_http3_security.py`）。
<!-- METARANG-7LANG-HEADER-END -->

# Metarang オープンソースメタバース / `security-http3-api` (`REPO-025`)

40 リポジトリ構成の **Metarang オープンソースメタバース** エコシステム（`100M+` 同時市民アーキテクチャ）向けの **MitM 耐性 HTTP/3 + QUIC + TLS 1.3 + デュアルホップ mTLS API セキュリティ境界**。

---

## 1. アーキテクチャ上の役割と 4D ガバナンス分類

`WORLD-OF-METARANG/security-http3-api`（`REPO-025`、運用エイリアス `REPO-019`、ライセンス `AGPL-3.0-only`）は、**Metarang オープンソースメタバース** の外部 API イングレスを保護するゼロオーバーライド転送・相互認証境界を定義し、継続的に監査します。外部クライアントは `udp/443` 上の **QUIC v1 (RFC 9000)** で **HTTP/3 (RFC 9114)** のみをネゴシエートし、**0-RTT アーリーデータを無効化**（`allow_0rtt false`）したうえで **TLS 1.3 (RFC 8446)** に厳格固定された **QUIC-TLS (RFC 9001)** を確立し、クライアントごとに分離された専用発行 CA に対して **エッジ mTLS**（`mode require_and_verify`）で検証される短寿命リーフ証明書（`<=90d`）を提示する必要があります。

公開 QUIC/TLS 1.3 を終端してセキュリティヘッダー（`Strict-Transport-Security`、`X-Content-Type-Options: nosniff`、`Server` 削除）を付与した後、Caddy ゲートウェイはプライベートサブネット経由で `api-backend.internal`（`10.20.0.20:8443`）へ独立した第 2 の **Hop-2 mTLS** 接続を確立します。mTLS はユーザー認可ではなくワークロード鍵の所有を証明するため、上流バックエンドは **タイムトンネル統合認証 (Time-Tunnel SSO)**（`sso-core`）が発行した **OAuth 2.1 JWT** トークンを固定非対称アルゴリズム（`ES256`、`ES384`、`RS256`）および変更系リクエストの `Idempotency-Key` ヘッダーとともに独立検証します。公開 `tcp/80` および `tcp/443` リスナーは禁止されており、ネットワーク干渉時にサイレントダウングレードではなくフェイルクローズとなります。機密性はホップバイホップで保護され、正しい TLS/mTLS は受動盗聴・不正 Wi-Fi・能動 MitM なりすましを防ぎますが、侵害されたエンドポイント、窃取済み資格情報、侵害された CA までは防御しません。

| ガバナンス次元 | コード検証済み真値（Ground-Truth） | 証跡ソース |
| :--- | :--- | :--- |
| **リポジトリ ID / スラッグ** | `REPO-025`（運用エイリアス `REPO-019`）· `WORLD-OF-METARANG/security-http3-api` | `audit-engine/catalog/index-40-repos.json` |
| **次元 1 — 科学分野** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **次元 2 — 実行プレーン** | `Edge-Worker`（`http3-quic-mtls-gateway`） | `catalog/index-40-repos.json` |
| **次元 3 — 重要度ティア** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **次元 4 — 監査バージョン / 準備度** | `AUDIT-v2026.12.19-R3` · **`78%`** 監査準備スコア | `audit-engine` ベースライン |
| **ベースライン Commit SHA (`main`)** | `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` | `git rev-parse origin/main` |
| **ライセンス / 所有者** | `AGPL-3.0-only` · グローバル CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **リポジトリ規模** | 追跡ファイル **19** 件（`.pyc` バイナリ **3** 件含む）· ソース/WF/Caddyfile **183** LOC（総コード **226** LOC） | AST および Git ツリー走査 |
| **索引シンボル（`code-graph`）** | **4** シンボル（ワークフロー 1 件 + Python 関数 3 件） | `code-graph` スナップショット |
| **自動テストスイート** | テストファイル **1** 件（`43` LOC、**3** `pytest` ケース） | `tests/test_http3_security_policy.py` |
| **アトミックロック連携先** | `ci-actions`, `core-microservices`, `sso-core` | リポジトリ横断依存メッシュ |

---

## 2. リポジトリ横断アーキテクチャと運用フロー

リファレンス Caddyfile または JSON セキュリティポリシーを変更するすべての Pull Request は、アトミックロック連携先（`ci-actions`、`core-microservices`、**タイムトンネル統合認証 (Time-Tunnel SSO)** `sso-core`）へ影響する前に **ci-actions@v2 4段階ゼロオーバーライド品質ゲート** で監査されます。

### 2.1 リポジトリ横断トポロジと影響範囲（Blast-Radius）グラフ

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

### 2.2 デュアルホップ mTLS とマージ前ポリシーゲートシーケンス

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

**影響範囲エッジ（`code-graph`）：** `security-http3-api` -> `ci-actions`（`enforces_zero_override_http3_policy_gate`）、`core-microservices`（`protects_upstream_api_ingress_with_dual_mtls`）、`sso-core`（`enforces_oauth2_jwt_es256_es384_rs256`）。`audit-engine` により継続監視されます（`tracks_readiness_and_policy_compliance`）。

---

## 3. コードベース構造とエクスポートシンボル完全一覧

`origin/main`（`d2f0fbb3e6d3`）上の全ソース、ワークフロー、ポリシー成果物は `code-graph/snapshots/repos/security-http3-api.symbols.json` に索引化されています。監査スクリプトは Python 3.12+ 標準ライブラリ（`json`、`re`、`sys`、`pathlib`）のみを使用し、外部実行時依存はゼロです。

| ファイルパス | 行数 (LOC) | 種別 | エクスポートシンボルおよびポリシー役割 |
| :--- | :---: | :--- | :--- |
| `scripts/validate_http3_security.py` | 87 LOC | `python` | `validate_policy_dict(policy)` (L7), `validate_caddyfile_text(text)` (L37), `run_repository_audit(repo_root)` (L60) |
| `scripts/__init__.py` | 0 LOC | `python` | テストおよびモジュールインポート用のパッケージマーカー |
| `configs/Caddyfile.h3-strict` | 36 LOC | `config_or_script` | 堅牢化 Caddy v2 H3 専用 + デュアルホップ mTLS リファレンス（`udp/443`、`tls1.3`、`allow_0rtt false`） |
| `policies/http3-zero-override-policy.json` | 35 行 | `json_policy` | 宣言型ベースライン（`METARANG-HTTP3-ZERO-OVERRIDE`、スキーマ `2.2.0`、`zero_override: true`） |
| `tests/test_http3_security_policy.py` | 43 LOC | `pytest` | 3 テスト：`test_canonical_repository_http3_zero_override_audit_passes`、`test_validator_rejects_0rtt_tls12_and_missing_mtls`、`test_policy_validator_blocks_override_bypass` |
| `.github/workflows/metarang-core.yml` | 60 LOC | `workflow` | `MetaRang Unified Governance & CI`（`ci-actions@v2` 呼び出し） |
| `metarang.dna.json` | 65 行 | `metadata` | リポジトリ DNA マニフェスト（分類不整合は `SEC-H3-04` で追跡） |
| `requirements.txt` | 2 行 | `packaging` | 外部実行時依存ゼロの宣言（標準ライブラリ専用監査ツール） |

- **`validate_policy_dict(policy)`：** `organization == "WORLD-OF-METARANG"`、`zero_override: true`、`allow_bypass: false`、`required_alpn == ["h3"]`、`tls1.3` 固定、`allow_0rtt_early_data: false`、TCP 80/443 禁止、エッジ `require_and_verify`、`backend_upstream_mtls: true`、`max_leaf_validity_days <= 90` を検証します。
- **`validate_caddyfile_text(text)`：** `allow_0rtt true`、レガシー `tls1.0/1.1/1.2`、`h1`/`h2` ダウングレード設定を拒否し、`allow_0rtt false`、`protocols tls1.3 tls1.3`、`protocols h3`、`mode require_and_verify`、`tls_client_auth`、`tls_trusted_ca_certs` を必須化します。
- **`run_repository_audit(repo_root)`：** `policies/http3-zero-override-policy.json` と `configs/Caddyfile.h3-strict` を統合監査し、違反時は終了コード `1` で終了します。

---

## 4. HTTP/3 ゼロオーバーライドポリシーおよびデュアルホップ mTLS 検証マトリクス

| 契約プロパティ | 強制値 | セキュリティ根拠 |
| :--- | :--- | :--- |
| `policy_id` / `schema_version` | `METARANG-HTTP3-ZERO-OVERRIDE` / `2.2.0` | `audit-engine` により追跡される不変の憲法級ベースライン |
| `zero_override` / `allow_bypass` | `true` / `false` | 場当たり的な例外許可や緊急ダウングレードフラグを禁止 |
| `required_alpn` / `listen_protocol` | `["h3"]` / `udp/443` | RFC 9000 QUIC 上の純粋 RFC 9114 HTTP/3。TCP 80/443 を完全禁止 |
| `min_tls_version` .. `max_tls_version` | `tls1.3` .. `tls1.3` | RFC 8446 / RFC 9001 の AEAD 暗号スイートと前方秘匿性を強制 |
| `allow_0rtt_early_data` | `false` | 状態変更ルートに対する QUIC 0-RTT リプレイ攻撃を排除 |
| `edge_client_auth_mode` | `require_and_verify` | エッジ QUIC ハンドシェイク時点で未認証クライアントを拒否 |
| `per_client_dedicated_issuing_ca` | `true` | 他クライアントに影響を与えず単一クライアントを即時失効可能 |
| `backend_upstream_mtls` | `true` | Hop-2 上流 mTLS（`tls_client_auth` + `tls_trusted_ca_certs`）を必須化 |
| `max_leaf_validity_days` | `<= 90` | 短寿命 X.509 リーフにより鍵漏洩時の露出期間を限定 |
| `token_requirements` | OAuth 2.1 JWT (`ES256`, `ES384`, `RS256`) + `Idempotency-Key` | 転送層ワークロード識別とユーザー認可を分離し変更操作のべき等性を保証 |

### 堅牢化 Caddyfile リファレンス（`configs/Caddyfile.h3-strict`）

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

### プログラムからのバリデータ呼び出し

```python
from pathlib import Path
from scripts.validate_http3_security import run_repository_audit

errors = run_repository_audit(Path("."))
if errors:
    raise SystemExit("\n".join(errors))
print("HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).")
```

---

## 5. 正確なインストール、ポリシー監査およびテストコマンド

**Python 3.12+**（外部実行時依存ゼロ）およびテスト実行用の `pytest` が必要です。`.pyc` ファイル生成を防ぐため、常に `PYTHONDONTWRITEBYTECODE=1` を指定してください。

```bash
# 1. リポジトリをクローンして移動
git clone https://github.com/WORLD-OF-METARANG/security-http3-api.git
cd security-http3-api

# 2. 任意：pytest 用の仮想環境を作成
python3 -m venv .venv && source .venv/bin/activate
pip install pytest==9.2.0

# 3. ゼロオーバーライド HTTP/3 およびデュアルホップ mTLS ポリシー監査を実行
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py

# 4. 全 pytest コンプライアンステストを実行（3/3 アサーション）
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/

# 5. 任意：ゲートウェイホスト上での Caddy v2 構文チェック
caddy validate --config configs/Caddyfile.h3-strict --adapter caddyfile
```

期待される出力：`HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).` に続き `3 passed`。

---

## 6. PKI パス、ネットワークポートおよびランタイム設定マトリクス

本番環境では公開 Web PKI、クライアント別 mTLS 信頼アンカー、内部バックエンド PKI を厳格に分離します。サービス秘密鍵は所有者専用（`0600`）の読み取り専用マウントとし、決してソース管理へコミットしないでください。

| コンポーネント / 成果物 | 正確なパスまたはソケット | 運用・暗号契約 |
| :--- | :--- | :--- |
| **公開 API 証明書・秘密鍵** | `/etc/metarang-pki/public/fullchain.pem` · `/etc/metarang-pki/public/privkey.pem` | `DNS:api.metarang.com` 用の公的信頼 CA チェーン（`serverAuth`、ECDSA P-256） |
| **エッジクライアント信頼バンドル** | `/etc/metarang-pki/client-trust/client-trust-bundle.pem` | `require_and_verify` 用の承認済みクライアント別発行 CA（`CA:true, pathlen:0`） |
| **ゲートウェイ上流 mTLS** | `/etc/metarang-pki/gateway/gateway-client.crt` · `/etc/metarang-pki/gateway/gateway-client.key` | Caddy をプライベートバックエンドへ認証する Hop-2 `clientAuth` リーフ（`<=90d`） |
| **内部バックエンドルート CA** | `/etc/metarang-pki/internal/backend-root-ca.crt` | バックエンド証明書チェーンを固定検証するプライベート信頼アンカー（`insecure_skip_verify` 禁止） |
| **公開イングレスソケット** | `udp/443`（`bind udp/0.0.0.0`、`https://api.metarang.com:443`） | 専用 QUIC/HTTP/3 エッジリスナー。`admin off`、`auto_https disable_redirects` |
| **禁止公開ポート** | `tcp/80`, `tcp/443` | TCP/平文ダウングレード経路を遮断するためクラウド・ホスト FW でブロック |
| **プライベートバックエンド上流** | `https://10.20.0.20:8443`（`tls_server_name api-backend.internal`） | ゲートウェイ mTLS と OAuth 2.1 JWT（`ES256`/`ES384`/`RS256`）を検証する内部サービス |

**緊急クライアント失効プロトコル：** 標準の Caddy ファイル信頼プールはハンドシェイクごとの CRL/OCSP 自動照会を行いません。そのため各クライアントへ専用発行 CA 配下の短寿命リーフ（`<=90d`、推奨 `<=30d`）を発行し、緊急失効時は該当発行 CA を除外した `/etc/metarang-pki/client-trust/client-trust-bundle.pem` へのアトミック置換、設定検証、Caddy リロード、およびネガティブハンドシェイク検証による即時拒否確認を実施します。

---

## 7. `ci-actions@v2` 4段階ゼロオーバーライド品質ゲートとアクティブ監査所見

`.github/workflows/metarang-core.yml` は明示的シークレット受け渡し（`GEMINI_API_KEY`、`secrets: inherit` 厳禁）により `WORLD-OF-METARANG/ci-actions@v2` の **ci-actions@v2 4段階ゼロオーバーライド品質ゲート** を強制します：

1. **`governance`（`reusable-pr-governance.yml@v2`）：** Conventional Commits、`git commit -s` による DCO 署名、有効な `Citizen-ID`、`task-hub` 連携 Issue、`AGPL-3.0-only` ライセンスを検証します。
2. **`auto-ci`（`reusable-auto-ci.yml@v2`）：** Python 検証、`pytest` アサーション、JSON スキーマ検証、厳格な `LF` 改行検証を実行します。
3. **`security-gate`（`reusable-security-gate.yml@v2`）：** Gitleaks、Semgrep SAST、Trivy、サードパーティ Action の 40 文字 Commit SHA 固定を検査し、インラインスキャナ回避注釈を禁止します。
4. **`ai-spec-gate`（`reusable-ai-spec-gate.yml@v2`、`needs: [governance, security-gate]`）：** `task-hub` 仕様に対する成果物を順次検証し、マージ時に XP 記録をトリガーします。

### アクティブフォレンジック監査所見（`AUDIT-v2026.12.19-R3` · 準備度 `78%`）

| 所見 ID | 深刻度 | 箇所 | 検証済み監査所見 | 対象 `Task-UID` |
| :--- | :---: | :--- | :--- | :--- |
| **`SEC-H3-01`** | **HIGH** | `scripts/validate_http3_security.py:7-34` | `validate_policy_dict()` が `token_requirements`（`require_oauth2_jwt`、`allowed_jwt_algs`、`require_idempotency_key_on_mutations`）および `per_client_dedicated_issuing_ca` を未検証のため、脆弱な JWT アルゴリズム（`none`/`HS256`）が黙認されます。 | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-02`** | **HIGH** | `scripts/validate_http3_security.py:37-57` | `validate_caddyfile_text()` が `#` コメントを除去せず正規表現評価し、`admin off`、`auto_https disable_redirects`、`bind udp/0.0.0.0`、HSTS、`tls_server_name` の検査を欠き、`max_leaf_validity_days <= 0` を許容します。 | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-03`** | **MEDIUM** | `scripts/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | `.gitignore` 不在により、コンパイル済み Python 3.14 `.pyc` バイナリ 3 件が `origin/main` にコミットされています。 | `MR-H3-02-CLEAN-PYC-AND-PIN` (P0) |
| **`SEC-H3-04`** | **MEDIUM** | `requirements.txt`, `metarang.dna.json` | テスト依存バージョン固定が欠如しており、`metarang.dna.json` が `AGENTS.md`/`audit-engine` と矛盾しています（`tier-2-domain-service` / `stateless_execution: false` 対 `Tier-0-Constitutional` / `http3-quic-mtls-gateway`）。 | `MR-H3-03-DNA-METADATA-SYNC` (P1) |
| **`SEC-H3-05`** | **MEDIUM** | `configs/Caddyfile.h3-strict:29` | 単一内部上流 IP `https://10.20.0.20:8443` をハードコードしており、CI の `caddy validate` および `protocols h1 h2`・`max_leaf_validity_days > 90` に対するネガティブテストが不足しています。 | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |
| **`PERF-H3-01`** | **MEDIUM** | `configs/Caddyfile.h3-strict` | 単一静的バックエンド構成であり、`100M+` 規模に必要なロードバランシングプール、能動 mTLS ヘルスプローブ、UDP バッファ調整、クライアント証明書別レート制限が未整備です。 | `MR-H3-05-HYPERSCALE-UPSTREAM` (P2) |
| **`TEST-H3-01`** | **MEDIUM** | `tests/test_http3_security_policy.py` | 現状 `pytest` 3 件のみ。ダウングレード、コメント化ディレクティブ、リーフ有効期限境界、JWT 改ざん、上流 CA ピニングを網羅する >=15 件のネガティブ検証が必要です。 | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |

---

## 8. `task-hub` Issue-First ワークフロー、XP 記録およびガバナンスボールト参照

`main` への直接プッシュは禁止されています。すべての貢献は **Metarang オープンソースメタバース** 単一受付ワークフローに従います：

1. **タスク受付：** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) で承認済み `Task-UID` と対応する本リポジトリのサブ Issue を取得します。
2. **ブランチ作成と検証：** `main` からブランチを作成し、`LF` 改行を維持してインラインスキャナ回避を避け、`PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/` を通過させます。
3. **バイリンガル引き継ぎ：** `docs/tasks/<TASK-UID>/README.md`（英語＋ペルシア語）に変更内容を記録します。
4. **DCO 署名と PR：** `git commit -s` でコミットし、`Task-UID`、`Citizen-ID`、`Closes WORLD-OF-METARANG/security-http3-api#<issue>` を PR 本文に記載します。
5. **XP 帰属記録：** すべての **ci-actions@v2 4段階ゼロオーバーライド品質ゲート** を通過してマージされると、貢献実績が **XP貢献台帳および国際エンジニア実績** に不変記録されます。

| ガバナンスボールト | 公式成果物 / 役割 |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/security-http3-api/FORENSIC_DOSSIER.md` および `catalog/index-40-repos.json` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/security-http3-api.symbols.json`（AST シンボル索引・影響範囲エッジ） |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/repos.json` および `topology/agents-guides/security-http3-api.GEMINI.md` |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | `@v2` 再利用可能 Governance・Auto-CI・Security・AI Spec ワークフロー |
| [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) | 中央 `Task-UID` レジストリおよび **XP貢献台帳および国際エンジニア実績** |
| [`WORLD-OF-METARANG/sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) | **タイムトンネル統合認証 (Time-Tunnel SSO)** OAuth 2.1 JWT 発行元およびデュアルホップ mTLS 上流バックエンド |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | エグゼクティブアーキテクチャ仕様およびエコシステムメディアレジストリ |

---

<!-- METARANG-GOV-GRAPH:START -->
## ライブ・ガバナンス、リポジトリ間トポロジー＆マスターシート・グラフ

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **標準ロールとアーキテクチャ層:** `security-http3-api` · `security` / `devops-cybersecurity` (`ci_profile: golang`) — HTTP/3 QUIC-only TLS 1.3 & dual-hop mTLS zero-trust edge gateway policy | درگاه امنیتی HTTP/3 QUIC، TLS 1.3 و mTLS دوسطحی بدون اعتماد متارنگ
- **GOV-STAGE-11 デリバリー経路:** 標準ガバナンス保護 `PR -> main` (`dokploy_stage_enabled: false`)
- **ガバナンス制御プレーン:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [リビング憲法 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上流プロバイダー:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions)
- **下流コンシューマー（`LOCKSTEP` ピア）:** なし（独立ノード）
- **登録済みコアアルゴリズム（`GOV-ALGO-10`）:** [`ALG-SEC-04`](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/scripts/validate_http3_security.py#L7-L34) (validate_policy_dict) · [中央レジストリ](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **ライブ 10 タブ Master Google Sheet（公開コメント権限ディープリンク）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
