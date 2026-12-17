"""Checks for validate.py, run with pytest.

This file is itself public and scanned by the validator, so every secret
and private path below is assembled from pieces, never written whole.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import validate  # noqa: E402  pylint: disable=wrong-import-position

REGISTER = {"Justichuu": "writing voice", "AI": "writing voice",
            "Someone": "attribution"}


def secret(text):
    return any(p.search(text) for p in validate.SECRET_SHAPES)


def private(text):
    return any(p.search(text) for p in validate.PRIVATE_PATH_SHAPES)


def test_this_checkout_passes():
    assert validate.main([]) == 0


def test_real_token_shapes_are_caught():
    assert secret("gh" + "p_" + "A" * 36)
    assert secret("github" + "_pat_" + "B" * 82)
    assert secret("s" + "k-ant-api03-" + "C" * 40)
    assert secret("s" + "k-proj-" + "D" * 40)
    assert secret("-----BEGIN " + "PRIVATE KEY-----")
    assert not secret("a task-list-of-many-words-here")


def test_private_paths_are_caught():
    assert private("C" + ":\\" + "Work\\notes\\")
    assert private("D" + ":/" + "Work/notes")
    assert private("see /" + "home/someone/x")
    assert private("see /" + "Users/" + "x")
    assert not private("https://example.com/home/page")


def test_voice_blocks_name_orphans_and_strangers():
    body = ["**Voice: AI.**", "a line", "", "loose prose",
            "**Voice: Someone.**", "**Voice: Justichuu.**", "mine"]
    blocks, orphans, unregistered = validate.voice_blocks(body, REGISTER)
    assert blocks == [("AI", ["a line", "loose prose"]),
                      ("Justichuu", ["mine"])]
    assert not orphans
    assert unregistered == ["**Voice: Someone.**"]
    assert validate.voice_blocks(["prose first"], REGISTER)[1] == [
        "prose first"]


def test_the_reserved_slot_belongs_to_the_human_voice(monkeypatch):
    monkeypatch.setattr(validate, "contributors", lambda: REGISTER)
    failures = []
    validate.validate_voice_rules(
        "X.md", ["**Voice: AI.**", validate.UNWRITTEN_SLOT], failures)
    assert failures == ["X.md: reserved-slot-outside-human-voice"]
    failures = []
    validate.validate_voice_rules(
        "X.md", ["**Voice: Justichuu.**", validate.UNWRITTEN_SLOT, "more"],
        failures)
    assert failures == ["X.md: reserved-slot-holds-other-text"]


def test_fences_and_chapters():
    lines, unclosed = validate.strip_fences("a\n```\nhidden\n```\nb")
    assert lines == ["a", "b"] and not unclosed
    assert validate.strip_fences("```\nnever closed")[1]
    assert validate.chapters(["intro", "## One", "x", "### sub", "## Two"]) == [
        ("One", ["x", "### sub"]), ("Two", [])]
    assert validate.declaration_is_first(["", validate.STRICT_VOICES, "x"])
    assert not validate.declaration_is_first(["x", validate.STRICT_VOICES])


def test_inventory_and_files(tmp_path, monkeypatch):
    failures = []
    validate.validate_inventory({"README.md", "extra.txt"}, failures)
    assert "extra.txt: unexpected-public-file" in failures
    assert "BOOK.md: required-file-missing" in failures
    monkeypatch.setattr(validate, "ROOT", tmp_path)
    dash = tmp_path / "a.md"
    dash.write_text("one \u2014 two", encoding="utf-8")
    binary = tmp_path / "b.png"
    binary.write_bytes(b"\x89PNG")
    failures = []
    for path in (dash, binary):
        validate.validate_public_file(path, failures)
    assert failures == ["a.md: long-dash-character",
                        "b.png: non-text-file-not-allowed"]
