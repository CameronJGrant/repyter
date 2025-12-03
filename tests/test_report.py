import os
from pathlib import Path

import pandas as pd

from repyter import Report, Section


def test_add_section_and_blocks():
    r = Report(title="T")
    sec = r.add_section("Summary")
    assert isinstance(sec, Section)
    r.add_block("<p>Hello</p>", section=sec)
    assert sec.blocks == ["<p>Hello</p>"]


def test_add_block_requires_section():
    r = Report(title="T")
    # No section yet, and no explicit section passed
    try:
        r.add_block("<p>oops</p>")
    except ValueError as e:
        assert "add_section()" in str(e)
    else:  # pragma: no cover - if it doesn't raise, the test should fail
        assert False, "Expected ValueError when no section is present"


def test_table_from_df_formats_floats():
    df = pd.DataFrame({"a": [1.234567, None], "b": [1, 2]})
    html = Report.table_from_df(df)
    # Basic checks
    assert "class=\"table\"" in html
    # Float should be formatted to 4 decimals by default
    assert "1.2346" in html


def test_render_creates_file(tmp_path):
    out_path = tmp_path / "out" / "report.html"
    r = Report(title="My Report")
    r.set_intro(Report.alert("Generated."))
    sec = r.add_section("Summary")
    df = pd.DataFrame({"Metric": ["Rows"], "Value": [10]})
    r.add_block(Report.table_from_df(df), section=sec)

    result = r.render(str(out_path))
    # Path returned is absolute
    assert Path(result).is_absolute()
    # File exists and is non-empty
    assert out_path.exists()
    assert out_path.stat().st_size > 0
