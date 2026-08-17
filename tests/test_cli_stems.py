from pathlib import Path

from souls.cli import _load_profiles, _profile_key


def test_profile_key_soul_uses_parent(tmp_path: Path):
    f = tmp_path / "forge" / "SOUL.md"
    f.parent.mkdir()
    f.write_text("forge body")
    assert _profile_key(f) == "forge"


def test_load_hermes_layout(tmp_path: Path):
    for name, body in (("forge", "never preach hold the file"), ("preuve", "never console weigh the receipt")):
        p = tmp_path / name / "SOUL.md"
        p.parent.mkdir()
        p.write_text(body)
    profiles = _load_profiles([str(tmp_path)])
    assert set(profiles) == {"forge", "preuve"}
    assert "SOUL" not in profiles
    assert profiles["forge"].startswith("never preach")


def test_load_explicit_soul_files(tmp_path: Path):
    a = tmp_path / "forge" / "SOUL.md"
    b = tmp_path / "preuve" / "SOUL.md"
    a.parent.mkdir(); b.parent.mkdir()
    a.write_text("never preach")
    b.write_text("never console")
    profiles = _load_profiles([str(a), str(b)])
    assert set(profiles) == {"forge", "preuve"}
