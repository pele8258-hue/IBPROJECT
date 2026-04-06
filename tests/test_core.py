from fix_project.core import count_fixed_items, build_report


def test_count_fixed_items():
    text = """
    [x] login timeout fix
    [ ] cache invalidation bug
    [X] docs update
    not a checklist line
    """
    result = count_fixed_items(text)
    assert result.total_items == 3
    assert result.fixed_items == 2


def test_build_report_with_items():
    result = count_fixed_items("[x] one\n[ ] two")
    assert build_report(result) == "Fix Project Status: 1/2 fixed (1 remaining)"


def test_build_report_without_items():
    result = count_fixed_items("plain text only")
    assert build_report(result) == "No fix tasks found."
