import json
from pathlib import Path

from scripts.validate_http3_security import (
    run_repository_audit,
    validate_caddyfile_text,
    validate_policy_dict,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_canonical_repository_http3_zero_override_audit_passes():
    errors = run_repository_audit(REPO_ROOT)
    assert errors == [], f"Expected zero audit errors, got: {errors}"


def test_validator_rejects_0rtt_tls12_and_missing_mtls():
    baseline = (REPO_ROOT / "configs/Caddyfile.h3-strict").read_text(encoding="utf-8")

    # Case 1: Enabling 0-RTT must be blocked
    insecure_0rtt = baseline.replace("allow_0rtt false", "allow_0rtt true")
    errs_0rtt = validate_caddyfile_text(insecure_0rtt)
    assert any("0-RTT" in e or "allow_0rtt" in e for e in errs_0rtt)

    # Case 2: Downgrading to TLS 1.2 must be blocked
    insecure_tls = baseline.replace("protocols tls1.3 tls1.3", "protocols tls1.2 tls1.3")
    errs_tls = validate_caddyfile_text(insecure_tls)
    assert any("TLS" in e or "tls1.3" in e for e in errs_tls)

    # Case 3: Relaxing mTLS client_auth must be blocked
    insecure_mtls = baseline.replace("mode require_and_verify", "mode verify_if_given")
    errs_mtls = validate_caddyfile_text(insecure_mtls)
    assert any("require_and_verify" in e for e in errs_mtls)


def test_policy_validator_blocks_override_bypass():
    policy = json.loads(
        (REPO_ROOT / "policies/http3-zero-override-policy.json").read_text(encoding="utf-8")
    )
    policy["allow_bypass"] = True
    errs = validate_policy_dict(policy)
    assert any("allow_bypass" in e for e in errs)
