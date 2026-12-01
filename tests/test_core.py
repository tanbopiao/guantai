from guantai.core import inspect, verify_pass, revoke


def test_issue_and_verify():
    r = inspect({"name": "甲"}, [lambda a: a.get("name")])
    assert r["ok"]
    assert verify_pass(r["pass_token"])["ok"]


def test_revoke_blocks():
    r = inspect({"name": "乙"}, [lambda a: True])
    token = r["pass_token"]
    revoke(token)
    assert not verify_pass(token)["ok"]


def test_bad_applicant_rejected():
    assert not inspect({}, [lambda a: a.get("name")])["ok"]
