import pytest

from comfy_wb import WF


def test_wan_i2v_topology():
    wf = WF().load_image("hero.png").wan_i2v(prompt="cinematic", motion=0.5, frames=49)
    graph = wf.build()

    expected = [
        "LoadImage",
        "CheckpointLoaderSimple",
        "CLIPLoader",
        "VAELoader",
        "CLIPTextEncode",
        "CLIPTextEncode",
        "WanImageToVideo",
        "KSampler",
        "VAEDecode",
    ]
    got = [graph[str(i)]["class_type"] for i in range(1, len(expected) + 1)]
    assert got == expected


def test_wan_i2v_ksampler_wiring():
    wf = WF().load_image("hero.png").wan_i2v(prompt="x")
    graph = wf.build()

    sampler_id = next(nid for nid, n in graph.items() if n["class_type"] == "KSampler")
    sampler = graph[sampler_id]["inputs"]

    assert isinstance(sampler["model"], list) and len(sampler["model"]) == 2
    assert isinstance(sampler["positive"], list)
    assert isinstance(sampler["negative"], list)
    assert isinstance(sampler["latent_image"], list)
    for key in ("model", "positive", "negative", "latent_image"):
        upstream_id = sampler[key][0]
        assert upstream_id in graph


def test_wan_i2v_with_save_video():
    wf = (
        WF()
        .load_image("hero.png")
        .wan_i2v(prompt="x", frames=49)
        .save_video("out.mp4", fps=24)
    )
    graph = wf.build()
    save_id = next(nid for nid, n in graph.items() if n["class_type"] == "VHS_VideoCombine")
    save = graph[save_id]["inputs"]
    assert save["filename_prefix"] == "out.mp4"
    assert save["frame_rate"] == 24
    upstream = save["images"][0]
    assert graph[upstream]["class_type"] == "VAEDecode"


def test_wan_i2v_needs_load_image():
    with pytest.raises(ValueError):
        WF().wan_i2v(prompt="no image")


def test_node_ids_are_strings_of_ints():
    wf = WF().load_image("a.png").wan_i2v(prompt="x").save_video("out.mp4")
    graph = wf.build()
    for nid in graph:
        assert isinstance(nid, str)
        assert int(nid) >= 1


def test_no_tuples_in_inputs():
    # ComfyUI rejects tuples; links must be lists.
    wf = WF().load_image("a.png").wan_i2v(prompt="x").save_video("out.mp4")
    graph = wf.build()

    def assert_no_tuples(v):
        assert not isinstance(v, tuple)
        if isinstance(v, list):
            for x in v:
                assert_no_tuples(x)
        elif isinstance(v, dict):
            for x in v.values():
                assert_no_tuples(x)

    for nid, n in graph.items():
        for v in n["inputs"].values():
            assert_no_tuples(v)
