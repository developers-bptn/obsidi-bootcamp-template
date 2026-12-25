"""Tests for the setup checker itself. Please do not edit."""
import check_setup


def test_render_summarises_results():
    out = check_setup.render([check_setup.Result("A", True, "fine"), check_setup.Result("B", False, "broken", "do this")])
    assert "[PASS] A: fine" in out and "[FAIL] B: broken" in out and "Fix: do this" in out
    assert out.strip().endswith("SETUP CHECK: 1/2 passed")


def test_a_broken_check_does_not_hide_the_others():
    def boom():
        raise RuntimeError("nope")

    results = check_setup.run_all([boom, lambda: check_setup.Result("ok", True, "fine")])
    assert [r.ok for r in results] == [False, True]




def test_a_tool_that_exits_with_an_error_is_not_a_pass(monkeypatch):
    monkeypatch.setattr(check_setup.shutil, "which", lambda name: "/usr/bin/" + name)
    monkeypatch.setattr(check_setup, "_run", lambda cmd: "")
    assert not check_setup.check_git().ok and not check_setup.check_uv().ok
