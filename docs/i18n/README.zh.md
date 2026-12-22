<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 0fdeea572e9f -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / security-http3-api" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/security-http3-api" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Caddyfile (HTTP/3 QUIC), JSON Security Policy" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="zh-CN" />
</div>

![审计版本](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40 仓库就绪度](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 条运维流程](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**官方语言 (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **架构角色 (`devops-cybersecurity` · `REPO-025`):** 零妥协（Zero-Override）HTTP/3 + QUIC + TLS 1.3 + 双跳 mTLS API 网关规范、加固 Caddy 参考配置（`configs/Caddyfile.h3-strict`）、声明式安全策略（`policies/http3-zero-override-policy.json`）及自动化 Python 合规审计器（`scripts/validate_http3_security.py`）。
<!-- METARANG-7LANG-HEADER-END -->

# Metarang 国际开源元宇宙 / `security-http3-api` (`REPO-025`)

面向 **Metarang 国际开源元宇宙** 40 仓库开源生态（支持 `100M+` 并发公民架构）的**抗中间人攻击（MitM-Resistant）HTTP/3 + QUIC + TLS 1.3 + 双跳 mTLS API 安全边界**。

---

## 1. 架构角色与 4D 治理分类法

`WORLD-OF-METARANG/security-http3-api`（`REPO-025`，运营别名 `REPO-019`，许可证 `AGPL-3.0-only`）定义并持续审计保护 **Metarang 国际开源元宇宙** 外部 API 入口的零妥协传输与双向认证边界。公网客户端必须仅通过 `udp/443` 上的 **QUIC v1 (RFC 9000)** 协商 **HTTP/3 (RFC 9114)**，建立严格锁定至 **TLS 1.3 (RFC 8446)** 且禁用 **0-RTT 早期数据**（`allow_0rtt false`）的 **QUIC-TLS (RFC 9001)** 连接，并提交短期客户端叶证书（`<=90d`），由边缘网关通过 **边缘 mTLS**（`mode require_and_verify`）对照按客户端隔离的专属签发 CA 进行验证。

在终止公网 QUIC/TLS 1.3 并注入安全响应头（`Strict-Transport-Security`、`X-Content-Type-Options: nosniff` 及移除 `Server`）后，Caddy 网关经由私有子网向 `api-backend.internal`（`10.20.0.20:8443`）发起第二条独立认证的 **双跳 mTLS（Hop-2）** 连接。由于 mTLS 证明的是工作负载私钥持有权而非用户业务权限，上游后端服务独立校验由 **时间隧道统一身份认证 (Time-Tunnel SSO)**（`sso-core`）签发的 **OAuth 2.1 JWT** 令牌（仅限固定非对称算法 `ES256`、`ES384`、`RS256`），并对变更操作强制要求 `Idempotency-Key` 标头。公网 `tcp/80` 与 `tcp/443` 监听端口被严格禁止，使网络干扰触发安全失败（fail-closed）而非静默降级。机密性按逐跳（hop-by-hop）提供：正确的 TLS/mTLS 校验可抵御被动窃听、恶意 Wi-Fi 和主动 MitM 伪造，但不保护已失陷的终端、被窃的活跃凭据或受攻陷的 CA。

| 治理维度 | 代码级验证真值（Ground-Truth） | 证据来源 |
| :--- | :--- | :--- |
| **仓库 ID 与标识** | `REPO-025`（运营别名 `REPO-019`）· `WORLD-OF-METARANG/security-http3-api` | `audit-engine/catalog/index-40-repos.json` |
| **维度 1 — 学科分支** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **维度 2 — 执行平面** | `Edge-Worker`（`http3-quic-mtls-gateway`） | `catalog/index-40-repos.json` |
| **维度 3 — 关键性层级** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **维度 4 — 审计版本与就绪度** | `AUDIT-v2026.12.19-R3` · **`78%`** 审计就绪度评分 | `audit-engine` 基线 |
| **基线提交 SHA（`main`）** | `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` | `git rev-parse origin/main` |
| **许可证与代码所有者** | `AGPL-3.0-only` · 全局 CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **仓库代码规模** | **19** 个受跟踪文件（含 **3** 个 `.pyc` 二进制文件）· **183** 行源码/工作流/Caddyfile LOC（总代码 **226** LOC） | AST 与 Git 树扫描 |
| **索引符号（`code-graph`）** | **4** 个已索引符号（1 个工作流 + 3 个 Python 函数） | `code-graph` 快照 |
| **自动化测试套件** | **1** 个测试文件（`43` LOC，**3** 个 `pytest` 用例） | `tests/test_http3_security_policy.py` |
| **原子锁关联仓库** | `ci-actions`, `core-microservices`, `sso-core` | 跨仓库依赖网格 |

---

## 2. 跨仓库架构与运维数据流

任何修改参考 Caddyfile 或 JSON 安全策略的 Pull Request，在影响原子锁关联节点（`ci-actions`、`core-microservices` 与 **时间隧道统一身份认证 (Time-Tunnel SSO)** `sso-core`）之前，都必须通过 **ci-actions@v2 四重零妥协质量门禁** 审查。

### 2.1 跨仓库拓扑与爆炸半径图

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

### 2.2 双跳 mTLS 与合并前策略门禁时序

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

**爆炸半径依赖边（`code-graph`）：** `security-http3-api` -> `ci-actions`（`enforces_zero_override_http3_policy_gate`）、`core-microservices`（`protects_upstream_api_ingress_with_dual_mtls`）、`sso-core`（`enforces_oauth2_jwt_es256_es384_rs256`）；受 `audit-engine` 持续监控（`tracks_readiness_and_policy_compliance`）。

---

## 3. 代码库剖析与完整导出符号清单

`origin/main`（`d2f0fbb3e6d3`）上的全部生产源码、工作流与策略产物均已索引至 `code-graph/snapshots/repos/security-http3-api.symbols.json`。合规审计器仅依赖 Python 3.12+ 标准库（`json`、`re`、`sys`、`pathlib`），实现零外部运行时依赖。

| 文件路径 | 代码行数（LOC） | 类型 | 导出符号与策略职责 |
| :--- | :---: | :--- | :--- |
| `scripts/validate_http3_security.py` | 87 LOC | `python` | `validate_policy_dict(policy)` (L7)、`validate_caddyfile_text(text)` (L37)、`run_repository_audit(repo_root)` (L60) |
| `scripts/__init__.py` | 0 LOC | `python` | Python 包标识文件，支持测试与模块导入 |
| `configs/Caddyfile.h3-strict` | 36 LOC | `config_or_script` | 加固版 Caddy v2 严格 H3 与双跳 mTLS 参考配置（`udp/443`、`tls1.3`、`allow_0rtt false`） |
| `policies/http3-zero-override-policy.json` | 35 行 | `json_policy` | 声明式安全基线（`METARANG-HTTP3-ZERO-OVERRIDE`，模式 `2.2.0`，`zero_override: true`） |
| `tests/test_http3_security_policy.py` | 43 LOC | `pytest` | 3 个用例：`test_canonical_repository_http3_zero_override_audit_passes`、`test_validator_rejects_0rtt_tls12_and_missing_mtls`、`test_policy_validator_blocks_override_bypass` |
| `.github/workflows/metarang-core.yml` | 60 LOC | `workflow` | `MetaRang Unified Governance & CI`（`ci-actions@v2` 调用入口） |
| `metarang.dna.json` | 65 行 | `metadata` | 仓库 DNA 机器清单（分类偏差已在 `SEC-H3-04` 中登记） |
| `requirements.txt` | 2 行 | `packaging` | 声明零外部运行时依赖；纯标准库安全审计器 |

- **`validate_policy_dict(policy)`：** 强制校验 `organization == "WORLD-OF-METARANG"`、`zero_override: true`、`allow_bypass: false`、`required_alpn == ["h3"]`、`tls1.3` 锁定、`allow_0rtt_early_data: false`、禁用 TCP 80/443、边缘 `require_and_verify`、`backend_upstream_mtls: true` 与 `max_leaf_validity_days <= 90`。
- **`validate_caddyfile_text(text)`：** 拒绝 `allow_0rtt true`、旧版 `tls1.0/1.1/1.2` 及 `h1`/`h2` 降级指令，同时要求配置 `allow_0rtt false`、`protocols tls1.3 tls1.3`、`protocols h3`、`mode require_and_verify`、`tls_client_auth` 与 `tls_trusted_ca_certs`。
- **`run_repository_audit(repo_root)`：** 统一审计 `policies/http3-zero-override-policy.json` 与 `configs/Caddyfile.h3-strict`，发现任何违规即以退出码 `1` 终止。

---

## 4. HTTP/3 零妥协策略与双跳 mTLS 验证矩阵

| 契约属性 | 强制策略值 | 安全依据 |
| :--- | :--- | :--- |
| `policy_id` / `schema_version` | `METARANG-HTTP3-ZERO-OVERRIDE` / `2.2.0` | 由 `audit-engine` 跟踪的不可变宪法级基线 |
| `zero_override` / `allow_bypass` | `true` / `false` | 杜绝临时豁免或紧急协议降级开关 |
| `required_alpn` / `listen_protocol` | `["h3"]` / `udp/443` | 纯 RFC 9114 HTTP/3 运行于 RFC 9000 QUIC；禁用 TCP 80 与 TCP 443 |
| `min_tls_version` .. `max_tls_version` | `tls1.3` .. `tls1.3` | 强制 RFC 8446 / RFC 9001 AEAD 加密套件与前向保密 |
| `allow_0rtt_early_data` | `false` | 消除 QUIC 0-RTT 对状态变更接口的重放攻击风险 |
| `edge_client_auth_mode` | `require_and_verify` | 在边缘 QUIC 握手阶段即拒绝未认证客户端 |
| `per_client_dedicated_issuing_ca` | `true` | 支持移除单一客户端签发 CA 实现瞬时吊销而不影响其他租户 |
| `backend_upstream_mtls` | `true` | 强制 Hop-2 上游 mTLS（`tls_client_auth` + `tls_trusted_ca_certs`） |
| `max_leaf_validity_days` | `<= 90` | 通过短期 X.509 叶证书限制密钥泄露后的暴露窗口 |
| `token_requirements` | OAuth 2.1 JWT (`ES256`, `ES384`, `RS256`) + `Idempotency-Key` | 将传输层工作负载身份与用户权限授权解耦并确保变更幂等性 |

### 加固版 Caddyfile 参考配置（`configs/Caddyfile.h3-strict`）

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

### 编程方式调用审计器

```python
from pathlib import Path
from scripts.validate_http3_security import run_repository_audit

errors = run_repository_audit(Path("."))
if errors:
    raise SystemExit("\n".join(errors))
print("HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).")
```

---

## 5. 精确安装、策略审计与测试命令

需要 **Python 3.12+**（零外部运行时依赖），运行测试套件时仅需 `pytest`。请始终设置 `PYTHONDONTWRITEBYTECODE=1` 以避免生成 `.pyc` 缓存文件。

```bash
# 1. 克隆并进入仓库
git clone https://github.com/WORLD-OF-METARANG/security-http3-api.git
cd security-http3-api

# 2. 可选：为 pytest 创建隔离虚拟环境
python3 -m venv .venv && source .venv/bin/activate
pip install pytest==9.2.0

# 3. 执行零妥协 HTTP/3 与双跳 mTLS 策略审计
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py

# 4. 运行完整 pytest 合规测试套件（3/3 断言）
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/

# 5. 可选：在网关主机上验证 Caddy v2 语法
caddy validate --config configs/Caddyfile.h3-strict --adapter caddyfile
```

预期输出：`HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).`，随后输出 `3 passed`。

---

## 6. PKI 路径、网络端口与运行时配置矩阵

生产部署严格隔离公网 Web PKI、按客户端划分的 mTLS 信任锚与内部后端 PKI。服务私钥必须采用仅所有者可读（`0600`）的只读挂载，严禁提交至版本控制。

| 组件 / 产物 | 精确路径或网络套接字 | 运维与密码学契约 |
| :--- | :--- | :--- |
| **公网 API 证书与私钥** | `/etc/metarang-pki/public/fullchain.pem` · `/etc/metarang-pki/public/privkey.pem` | 公信 CA 签发的 `DNS:api.metarang.com` 证书链（`serverAuth`，ECDSA P-256） |
| **边缘客户端信任包** | `/etc/metarang-pki/client-trust/client-trust-bundle.pem` | 已批准的按客户端专属签发 CA 集合（`CA:true, pathlen:0`），供 `require_and_verify` 使用 |
| **网关上游 mTLS 凭据** | `/etc/metarang-pki/gateway/gateway-client.crt` · `/etc/metarang-pki/gateway/gateway-client.key` | Hop-2 `clientAuth` 叶证书（`<=90d`），用于 Caddy 向私有后端认证 |
| **内部后端根 CA** | `/etc/metarang-pki/internal/backend-root-ca.crt` | 固定校验后端服务端证书链的私有信任锚（禁止 `insecure_skip_verify`） |
| **公网入口套接字** | `udp/443`（`bind udp/0.0.0.0`，`https://api.metarang.com:443`） | 独占 QUIC/HTTP/3 边缘监听器；强制 `admin off` 与 `auto_https disable_redirects` |
| **禁用公网端口** | `tcp/80`, `tcp/443` | 在云安全组与主机防火墙层面封禁，彻底阻断 TCP 或明文降级路径 |
| **私有后端上游** | `https://10.20.0.20:8443`（`tls_server_name api-backend.internal`） | 私有子网后端，验证网关 mTLS 与 OAuth 2.1 JWT（`ES256`/`ES384`/`RS256`） |

**紧急客户端吊销协议：** Caddy 标准文件信任池不会在每次握手时自动查询 CRL/OCSP。因此每个客户端均在专属签发 CA 下获取短期叶证书（`<=90d`，建议 `<=30d`）；紧急吊销通过原子替换移除该签发 CA 后的 `/etc/metarang-pki/client-trust/client-trust-bundle.pem`、验证配置、重载 Caddy 并执行反向握手探测以确认立即拒绝。

---

## 7. `ci-actions@v2` 四重零妥协治理与活跃取证审计记录

`.github/workflows/metarang-core.yml` 通过显式密钥传递（`GEMINI_API_KEY`，严禁 `secrets: inherit`）调用来自 `WORLD-OF-METARANG/ci-actions@v2` 的 **ci-actions@v2 四重零妥协质量门禁**：

1. **`governance`（`reusable-pr-governance.yml@v2`）：** 校验 Conventional Commits、`git commit -s` DCO 签署、有效 `Citizen-ID`、关联的 `task-hub` 议题与 `AGPL-3.0-only` 许可要求。
2. **`auto-ci`（`reusable-auto-ci.yml@v2`）：** 执行 Python 策略审计、`pytest` 断言、JSON 架构检查与严格 `LF` 换行符验证。
3. **`security-gate`（`reusable-security-gate.yml@v2`）：** 运行 Gitleaks、Semgrep SAST、Trivy、第三方 Action 40 位 Commit SHA 锁定检查，并严禁任何内联扫描器绕过标注。
4. **`ai-spec-gate`（`reusable-ai-spec-gate.yml@v2`，`needs: [governance, security-gate]`）：** 按顺序对照 `task-hub` 规范校验交付物并在合并时触发 XP 归因记录。

### 活跃取证审计发现（`AUDIT-v2026.12.19-R3` · 就绪度 `78%`）

| 发现编号 | 严重性 | 位置 | 已核实取证观察 | 目标 `Task-UID` |
| :--- | :---: | :--- | :--- | :--- |
| **`SEC-H3-01`** | **HIGH** | `scripts/validate_http3_security.py:7-34` | `validate_policy_dict()` 未校验 `token_requirements`（`require_oauth2_jwt`、`allowed_jwt_algs`、`require_idempotency_key_on_mutations`）及 `per_client_dedicated_issuing_ca`，导致弱 JWT 算法（`none`/`HS256`）静默通过 CI。 | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-02`** | **HIGH** | `scripts/validate_http3_security.py:37-57` | `validate_caddyfile_text()` 未剥离 `#` 注释即运行正则，遗漏 `admin off`、`auto_https disable_redirects`、`bind udp/0.0.0.0`、HSTS 与 `tls_server_name` 校验，且允许 `max_leaf_validity_days <= 0`。 | `MR-H3-01-VALIDATOR-HARDEN` (P0) |
| **`SEC-H3-03`** | **MEDIUM** | `scripts/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | 因缺少 `.gitignore`，3 个编译后的 Python 3.14 `.pyc` 字节码文件已提交至 `origin/main`。 | `MR-H3-02-CLEAN-PYC-AND-PIN` (P0) |
| **`SEC-H3-04`** | **MEDIUM** | `requirements.txt`, `metarang.dna.json` | 缺少测试依赖版本锁定；`metarang.dna.json` 与 `AGENTS.md`/`audit-engine` 冲突（`tier-2-domain-service` / `stateless_execution: false` 与 `Tier-0-Constitutional` / `http3-quic-mtls-gateway` 不一致）。 | `MR-H3-03-DNA-METADATA-SYNC` (P1) |
| **`SEC-H3-05`** | **MEDIUM** | `configs/Caddyfile.h3-strict:29` | 硬编码单一内部上游 IP `https://10.20.0.20:8443`，且缺少 CI `caddy validate` 校验以及针对 `protocols h1 h2` 与 `max_leaf_validity_days > 90` 的负向测试。 | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |
| **`PERF-H3-01`** | **MEDIUM** | `configs/Caddyfile.h3-strict` | 单一静态上游缺少负载均衡池、主动 mTLS 健康探针、UDP 缓冲区调优与按客户端证书限流，尚不足以支撑 `100M+` 并发规模。 | `MR-H3-05-HYPERSCALE-UPSTREAM` (P2) |
| **`TEST-H3-01`** | **MEDIUM** | `tests/test_http3_security_policy.py` | 仅包含 3 个 `pytest` 用例；需扩展至 >=15 个负向断言，覆盖协议降级、注释指令、叶证书期限边界、JWT 算法篡改及上游 CA 锁定。 | `MR-H3-04-CADDY-VALIDATE-CI` (P1) |

---

## 8. `task-hub` 议题优先流程、XP 归因与治理库交叉引用

禁止向 `main` 直接推送。所有贡献均遵循 **Metarang 国际开源元宇宙** 单一入口工程流程：

1. **议题受理：** 在 [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) 认领经批准的 `Task-UID` 及对应的本仓库子议题。
2. **分支与校验：** 从 `main` 切出分支，保持严格 `LF` 换行，严禁添加任何内联扫描器绕过标记，并执行 `PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_http3_security.py && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`。
3. **双语交接文档：** 在 `docs/tasks/<TASK-UID>/README.md` 记录英文与波斯语双语技术交接。
4. **DCO 签署与 PR：** 使用 `git commit -s` 提交，在 PR 正文中声明 `Task-UID`、`Citizen-ID` 及 `Closes WORLD-OF-METARANG/security-http3-api#<issue>`。
5. **XP 记账：** 通过全部 **ci-actions@v2 四重零妥协质量门禁** 并完成合并后，贡献积分将不可篡改地计入 **XP 贡献积分账本与国际工程履历**。

| 治理库 | 权威产物 / 角色 |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/security-http3-api/FORENSIC_DOSSIER.md` 与 `catalog/index-40-repos.json` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/security-http3-api.symbols.json`（AST 符号索引与爆炸半径依赖边） |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/repos.json` 与 `topology/agents-guides/security-http3-api.GEMINI.md` |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | `@v2` 可复用 Governance、Auto-CI、Security 与 AI Spec 工作流 |
| [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) | 中央 `Task-UID` 注册中心与 **XP 贡献积分账本与国际工程履历** 归因 |
| [`WORLD-OF-METARANG/sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) | **时间隧道统一身份认证 (Time-Tunnel SSO)** OAuth 2.1 JWT 签发方与上游双跳 mTLS 后端 |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | 行政架构规范与生态视觉媒体注册表 |

---

<!-- METARANG-GOV-GRAPH:START -->
## 实时治理、跨仓库拓扑与主表（Master Sheet）图谱

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **规范角色与架构层:** `security-http3-api` · `security` / `devops-cybersecurity` (`ci_profile: golang`) — HTTP/3 QUIC-only TLS 1.3 & dual-hop mTLS zero-trust edge gateway policy | درگاه امنیتی HTTP/3 QUIC، TLS 1.3 و mTLS دوسطحی بدون اعتماد متارنگ
- **GOV-STAGE-11 交付路径:** 标准受控 `PR -> main` 流程 (`dokploy_stage_enabled: false`)
- **治理控制平面仓库:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [动态治理宪章 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上游提供方:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions)
- **下游消费方（`LOCKSTEP` 协同节点）:** 无（独立节点或控制平面）
- **已编目核心算法（`GOV-ALGO-10`）:** [`ALG-SEC-04`](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/scripts/validate_http3_security.py#L7-L34) (validate_policy_dict) · [中央注册表](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **10 标签页主 Google Sheet 实时公开链接（Commenter 权限）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
