import pytest

from modules.processors.augias_x_processor import AugiasXProcessor


def test_rejects_non_access_file(tmp_path):
    path = tmp_path / "export.csv"
    path.touch()
    with pytest.raises(ValueError, match="MS Access file"):
        AugiasXProcessor(str(path), lambda _: None)


def test_rejects_missing_file(tmp_path):
    with pytest.raises(ValueError, match="does not exist"):
        AugiasXProcessor(str(tmp_path / "missing.mdb"), lambda _: None)
