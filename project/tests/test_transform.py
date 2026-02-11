from pathlib import Path

from etl.transform import transform_ifrs_table, transform_variants_table


def test_transform_ifrs_table(tmp_path: Path):
    input_html = Path("sample_data/raw/table_0.html")
    out_csv = tmp_path / "ifrs.csv"
    df = transform_ifrs_table(input_html, out_csv)
    assert list(df.columns) == ["age_group", "ifr"]
    assert out_csv.exists()


def test_transform_variants_table(tmp_path: Path):
    input_html = Path("sample_data/raw/table_1.html")
    out_csv = tmp_path / "variants.csv"
    df = transform_variants_table(input_html, out_csv)
    assert list(df.columns) == ["name", "lineage", "detected", "countries", "priority"]
    assert out_csv.exists()
