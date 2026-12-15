import json
import re
import sys
from pathlib import Path


def validate_policy_dict(policy: dict) -> list[str]:
    errors = []
    if policy.get("organization") != "WORLD-OF-METARANG":
        errors.append("policy.organization must be 'WORLD-OF-METARANG'")
    if policy.get("zero_override") is not True:
        errors.append("policy.zero_override must be True")
    if policy.get("allow_bypass") is not False:
        errors.append("policy.allow_bypass must be False")

    tr = policy.get("transport_requirements", {})
    if tr.get("required_alpn") != ["h3"]:
        errors.append("transport_requirements.required_alpn must be strictly ['h3']")
    if tr.get("min_tls_version") != "tls1.3" or tr.get("max_tls_version") != "tls1.3":
        errors.append("transport_requirements must pin min/max TLS version to 'tls1.3'")
    if tr.get("allow_0rtt_early_data") is not False:
        errors.append("transport_requirements.allow_0rtt_early_data must be False")
    if not tr.get("forbid_public_tcp_80") or not tr.get("forbid_public_tcp_443"):
        errors.append("transport_requirements must forbid public TCP 80 and TCP 443 downgrade listeners")

    mtls = policy.get("mtls_requirements", {})
    if mtls.get("edge_client_auth_mode") != "require_and_verify":
        errors.append("mtls_requirements.edge_client_auth_mode must be 'require_and_verify'")
    if mtls.get("backend_upstream_mtls") is not True:
        errors.append("mtls_requirements.backend_upstream_mtls must be True")
    if int(mtls.get("max_leaf_validity_days", 999)) > 90:
        errors.append("mtls_requirements.max_leaf_validity_days must not exceed 90 days")

    return errors


def validate_caddyfile_text(text: str) -> list[str]:
    errors = []
    if re.search(r"allow_0rtt\s+true", text, re.IGNORECASE):
        errors.append("Forbidden 'allow_0rtt true' detected (QUIC 0-RTT replay risk)")
    if not re.search(r"allow_0rtt\s+false", text):
        errors.append("Missing explicit 'allow_0rtt false' guard in Caddy server block")
    if re.search(r"tls1\.[012]\b", text, re.IGNORECASE):
        errors.append("Legacy TLS version (< 1.3) detected in Caddy configuration")
    if not re.search(r"protocols\s+tls1\.3\s+tls1\.3", text):
        errors.append("Missing strict 'protocols tls1.3 tls1.3' enforcement")
    if not re.search(r"protocols\s+h3\b", text):
        errors.append("Missing strict 'protocols h3' HTTP/3-only listener constraint")
    if re.search(r"protocols\s+[^\n]*\bh[12]\b", text):
        errors.append("Forbidden HTTP/1.1 or HTTP/2 downgrade protocol enabled on H3-strict listener")
    if not re.search(r"mode\s+require_and_verify", text):
        errors.append("Missing 'mode require_and_verify' in edge client_auth mTLS block")
    if not re.search(r"tls_client_auth\s+\S+\s+\S+", text):
        errors.append("Missing upstream backend mTLS 'tls_client_auth' directive")
    if not re.search(r"tls_trusted_ca_certs\s+\S+", text):
        errors.append("Missing upstream backend 'tls_trusted_ca_certs' pinning directive")
    return errors


def run_repository_audit(repo_root: Path) -> list[str]:
    errors = []
    policy_path = repo_root / "policies/http3-zero-override-policy.json"
    caddy_path = repo_root / "configs/Caddyfile.h3-strict"

    if not policy_path.exists():
        errors.append(f"Missing policy file: {policy_path}")
    else:
        policy = json.loads(policy_path.read_text(encoding="utf-8"))
        errors.extend(validate_policy_dict(policy))

    if not caddy_path.exists():
        errors.append(f"Missing reference Caddy config: {caddy_path}")
    else:
        errors.extend(validate_caddyfile_text(caddy_path.read_text(encoding="utf-8")))

    return errors


if __name__ == "__main__":
    root_dir = Path(__file__).resolve().parent.parent
    audit_errors = run_repository_audit(root_dir)
    if audit_errors:
        print("HTTP/3 Zero-Override Security Audit FAILED:")
        for item in audit_errors:
            print(" -", item)
        sys.exit(1)
    print("HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS Zero-Override Audit PASSED (100%).")
