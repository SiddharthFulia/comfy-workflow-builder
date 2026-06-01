import pytest

from comfy_wb.graph.node import Node
from comfy_wb.graph.validate import GraphError, find_cycle, find_missing_inputs, validate


def test_no_cycle():
    nodes = [
        Node(id="1", class_type="A"),
        Node(id="2", class_type="B", inputs={"x": ["1", 0]}),
    ]
    assert find_cycle(nodes) is None
    validate(nodes)


def test_self_loop():
    nodes = [Node(id="1", class_type="A", inputs={"x": ["1", 0]})]
    cyc = find_cycle(nodes)
    assert cyc is not None
    assert "1" in cyc
    with pytest.raises(GraphError):
        validate(nodes)


def test_two_step_cycle():
    nodes = [
        Node(id="1", class_type="A", inputs={"x": ["2", 0]}),
        Node(id="2", class_type="B", inputs={"y": ["1", 0]}),
    ]
    assert find_cycle(nodes) is not None
    with pytest.raises(GraphError):
        validate(nodes)


def test_three_step_cycle():
    nodes = [
        Node(id="1", class_type="A", inputs={"x": ["3", 0]}),
        Node(id="2", class_type="B", inputs={"y": ["1", 0]}),
        Node(id="3", class_type="C", inputs={"z": ["2", 0]}),
    ]
    assert find_cycle(nodes) is not None
    with pytest.raises(GraphError):
        validate(nodes)


def test_missing_input():
    nodes = [
        Node(id="1", class_type="A", inputs={"x": ["999", 0]}),
    ]
    missing = find_missing_inputs(nodes)
    assert missing == [("1", "x", "999")]
    with pytest.raises(GraphError):
        validate(nodes)


def test_duplicate_id():
    nodes = [
        Node(id="1", class_type="A"),
        Node(id="1", class_type="B"),
    ]
    with pytest.raises(GraphError):
        validate(nodes)


def test_diamond_is_not_a_cycle():
    nodes = [
        Node(id="1", class_type="Src"),
        Node(id="2", class_type="L", inputs={"x": ["1", 0]}),
        Node(id="3", class_type="R", inputs={"x": ["1", 0]}),
        Node(id="4", class_type="Sink", inputs={"a": ["2", 0], "b": ["3", 0]}),
    ]
    validate(nodes)
