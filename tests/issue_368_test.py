"""Issue #368: directed item and attribute parameters must stay visible."""

import pytest

import sysmlpy
from sysmlpy.usage import ActionParameter


@pytest.mark.parametrize("kind", ["", "item", "attribute"])
def test_directed_parameters_include_all_supported_usage_kinds(kind):
    qualifier = f"{kind} " if kind else ""
    model = sysmlpy.loads(
        "package P { action def Job { "
        f"in {qualifier}request; out {qualifier}reply; "
        "} }"
    )
    job = model.find_one("Job")

    assert job.action_parameters == [
        ActionParameter("request", None, "in"),
        ActionParameter("reply", None, "out"),
    ]
    assert job.action_inputs == [("request", None)]
    assert job.action_outputs == [("reply", None)]


def test_undirected_items_and_attributes_are_not_parameters():
    model = sysmlpy.loads(
        "package P { action def Job { item request; attribute reply; } }"
    )
    job = model.find_one("Job")

    assert job.action_parameters == []
    assert job.action_inputs == []
    assert job.action_outputs == []
