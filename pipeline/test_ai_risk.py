"""Tests of the AI risk check (pipeline/ai_risk.py). Run: python3 -m pytest pipeline/test_ai_risk.py"""
import ai_risk

BASE = {"ai_act_tier": "minimal", "data_level": 1, "rationale": "public specs", "confirmed_by": "a person", "account": "corporate"}


def run(ai=None, agents=None, env=None):
    prof = {"agents": agents or {}}
    if ai is not None:
        prof["ai_risk"] = ai
    ok, err, warn, _ = ai_risk.check(prof, env=env or {})
    return ok, err, warn


def test_public_on_anthropic_passes():
    assert run(BASE)[0]


def test_missing_block_fails():
    ok, err, _ = run(None)
    assert not ok and "no ai_risk in the governance layer" in err[0]


def test_internal_data_refuses_external_provider():
    ok, err, _ = run({**BASE, "data_level": 2})
    assert not ok and any("not allowed at data level 2" in e for e in err)


def test_internal_data_on_bedrock_eu_passes():
    assert run({**BASE, "data_level": 2}, env={"CLAUDE_CODE_USE_BEDROCK": "1"})[0]


def test_level_3_only_ec_internal():
    ok, err, _ = run({**BASE, "data_level": 3}, agents={"provider": "ollama-local"})
    assert not ok
    assert not run({**BASE, "data_level": 3}, agents={"provider": "gpt-at-ec"})[0]   # GPT@EC: cleared up to CU
    assert run({**BASE, "data_level": 3}, agents={"provider": "ai-at-ec-mistral"})[0]


def test_level_4_always_fails():
    ok, err, _ = run({**BASE, "data_level": 4}, agents={"provider": "ai-at-ec-mistral"})
    assert not ok and any("data_level 4" in e for e in err)


def test_prohibited_and_unconfirmed_high_risk_fail():
    assert not run({**BASE, "ai_act_tier": "prohibited"})[0]
    assert not run({**BASE, "ai_act_tier": "high-risk", "confirmed_by": ""})[0]
    assert run({**BASE, "ai_act_tier": "high-risk"})[0]


def test_unknown_model_fails():
    ok, err, _ = run(BASE, agents={"models": {"write_code": "some-other-model"}})
    assert not ok and "not in the allow-list models" in err[0]


def test_web_tools_refused_above_level_1():
    ok, err, _ = run({**BASE, "data_level": 2}, agents={"provider": "gpt-at-ec", "allowed_tools": ["Read", "WebFetch"]})
    assert not ok and any("WebFetch" in e for e in err)


def test_personal_account_fails():
    assert not run({**BASE, "account": "personal"})[0]


def test_acknowledgement_line():
    line = ai_risk.acknowledgement(["sonnet", "default"], year=2026)
    assert line == "© European Union 2026. Some content was created using Claude Code (Anthropic, models sonnet)."


def _with_governance(gov, ai, agents=None, env=None):
    saved = ai_risk.governance
    ai_risk.governance = lambda: (gov, "governance/ai-risk.yaml")
    try:
        return run(ai, agents, env)
    finally:
        ai_risk.governance = saved


def test_governance_value_is_inherited():
    ok, err, _ = _with_governance(BASE, None)
    assert ok, err


def test_component_may_tighten_governance():
    ok, err, _ = _with_governance(BASE, {"data_level": 2}, env={"CLAUDE_CODE_USE_BEDROCK": "1"})
    assert ok, err


def test_component_may_not_loosen_governance():
    ok, err, _ = _with_governance({**BASE, "data_level": 2}, {"data_level": 1})
    assert not ok and any("looser" in e for e in err)
