from comfy_wb.graph.dump import dump
from comfy_wb.graph.node import Node


def test_dump_header_includes_count():
    nodes = [Node(id="1", class_type="LoadImage", inputs={"image": "a.png"})]
    text = dump(nodes)
    assert "WF (1 nodes)" in text


def test_dump_shows_literals_and_links():
    nodes = [
        Node(id="1", class_type="LoadImage", inputs={"image": "a.png"}),
        Node(id="2", class_type="VAEDecode", inputs={"samples": ["1", 0], "vae": ["3", 1]}),
    ]
    text = dump(nodes)
    assert "[1] LoadImage" in text
    assert "image='a.png'" in text
    assert "[2] VAEDecode" in text
    assert "[1,0]" in text
    assert "[3,1]" in text


def test_dump_truncates_long_literals():
    nodes = [
        Node(id="1", class_type="X", inputs={"prompt": "a" * 200}),
    ]
    text = dump(nodes)
    assert "a" * 200 not in text
    assert "..." in text
