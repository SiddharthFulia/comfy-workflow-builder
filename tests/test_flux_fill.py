import pytest

from comfy_wb import WF


def test_flux_fill_topology():
    wf = WF().load_image("scene.png").flux_fill(mask="mask.png", prompt="add a sofa")
    graph = wf.build()

    class_types = [graph[str(i)]["class_type"] for i in sorted(graph, key=int)]
    assert class_types[0] == "LoadImage"
    assert class_types[1] == "LoadImage"
    assert "DualCLIPLoader" in class_types
    assert "InpaintModelConditioning" in class_types
    assert "KSampler" in class_types
    assert "VAEDecode" in class_types


def test_flux_fill_mask_uses_mask_output_slot():
    wf = WF().load_image("scene.png").flux_fill(mask="mask.png", prompt="x")
    graph = wf.build()
    ic = next(n for n in graph.values() if n["class_type"] == "InpaintModelConditioning")
    # mask input must come from LoadImage slot 1 (mask output).
    mask_link = ic["inputs"]["mask"]
    assert isinstance(mask_link, list)
    assert mask_link[1] == 1
    upstream = graph[mask_link[0]]
    assert upstream["class_type"] == "LoadImage"
    assert upstream["inputs"]["image"] == "mask.png"


def test_flux_fill_then_save_image():
    wf = (
        WF()
        .load_image("scene.png")
        .flux_fill(mask="mask.png", prompt="x")
        .save_image("inpainted")
    )
    graph = wf.build()
    save = next(n for n in graph.values() if n["class_type"] == "SaveImage")
    assert save["inputs"]["filename_prefix"] == "inpainted"


def test_flux_fill_needs_load_image():
    with pytest.raises(ValueError):
        WF().flux_fill(mask="m.png", prompt="no scene")
