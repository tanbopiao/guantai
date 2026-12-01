"""关台核心算子：查验放行。铭文：过台必检，放行有凭。"""
from __future__ import annotations
import hashlib, json
from typing import Any, Dict, List

_PASSES: Dict[str, Dict[str, Any]] = {}


def _digest(payload: Dict[str, Any]) -> str:
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:32]


def inspect(applicant: Dict[str, Any], rules: List[Any]) -> Dict[str, Any]:
    """查验：按规核申请，合格发凭（带哈希）。"""
    violations = [f"rule_{i+1}" for i, ok in enumerate(r(applicant) for r in rules) if not ok]
    if violations:
        return {"ok": False, "violations": violations}
    token = _digest({"applicant": applicant})
    _PASSES[token] = {"applicant": applicant, "revoked": False}
    return {"ok": True, "pass_token": token}


def verify_pass(token: str) -> Dict[str, Any]:
    """验凭：凭真且未吊销方可过。"""
    rec = _PASSES.get(token)
    if rec is None:
        return {"ok": False, "reason": "unknown_token"}
    if rec["revoked"]:
        return {"ok": False, "reason": "revoked"}
    return {"ok": True}


def revoke(token: str) -> Dict[str, Any]:
    """吊销：凭即失效，留痕。"""
    if token not in _PASSES:
        return {"ok": False, "reason": "unknown_token"}
    _PASSES[token]["revoked"] = True
    return {"ok": True}


DISPATCH = {"inspect": inspect, "verify_pass": verify_pass, "revoke": revoke}
TOOLS_META = {
    "inspect": {"desc": "按规查验，合格发凭", "schema": {"type": "object", "properties": {"applicant": {"type": "object"}}, "required": ["applicant"]}},
    "verify_pass": {"desc": "验凭（真且未吊销）", "schema": {"type": "object", "properties": {"token": {"type": "string"}}, "required": ["token"]}},
    "revoke": {"desc": "吊销凭据（留痕）", "schema": {"type": "object", "properties": {"token": {"type": "string"}}, "required": ["token"]}},
}
