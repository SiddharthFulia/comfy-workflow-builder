from pathlib import Path

from comfy_wb import WF
from comfy_wb.models_check import check, list_present


def _populate(tmp_path: Path, *names: str) -> Path:
    (tmp_path / "checkpoints").mkdir()
    (tmp_path / "vae").mkdir()
    (tmp_path / "clip").mkdir()
    for n in names:
        if "vae" in n.lower():
            (tmp_path / "vae" / n).write_text("x")
        elif "clip" in n.lower():
            (tmp_path / "clip" / n).write_text("x")
        else:
            (tmp_path / "checkpoints" / n).write_text("x")
    return tmp_path


def test_list_present(tmp_path):
    _populate(tmp_path, "a.safetensors", "b.safetensors")
    assert list_present(tmp_path) == {"a.safetensors", "b.safetensors"}


def test_check_all_present(tmp_path):
    _populate(
        tmp_path,
        "wan_i2v_14B.safetensors",
        "clip_l.safetensors",
        "wan_vae.safetensors",
    )
    graph = WF().load_image("a.png").wan_i2v(prompt="x").build()
    assert check(graph, tmp_path) == []


def test_check_reports_missing(tmp_path):
    _populate(tmp_path, "wan_i2v_14B.safetensors")
    graph = WF().load_image("a.png").wan_i2v(prompt="x").build()
    missing = check(graph, tmp_path)
    names = {n for _, _, n in missing}
    assert "clip_l.safetensors" in names
    assert "wan_vae.safetensors" in names


def test_check_missing_dir_returns_all(tmp_path):
    graph = WF().load_image("a.png").wan_i2v(prompt="x").build()
    missing = check(graph, tmp_path / "does-not-exist")
    names = {n for _, _, n in missing}
    assert "wan_i2v_14B.safetensors" in names
    assert "clip_l.safetensors" in names
    assert "wan_vae.safetensors" in names
