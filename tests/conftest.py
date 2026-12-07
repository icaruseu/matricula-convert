from __future__ import annotations

import logging
from collections.abc import Callable
from typing import TYPE_CHECKING

import pandas as pd
import pytest

if TYPE_CHECKING:
    from modules.processors.augias_processor import AugiasProcessor

# Logger opens a log file in the working directory unless its logger
# already has a handler, and modules create it on import. This runs
# before any test module imports the application.
logging.getLogger("Matricula-Convert Logger").addHandler(logging.NullHandler())

type ProcessorFactory = Callable[
    [type[AugiasProcessor], dict[str, pd.DataFrame]], AugiasProcessor
]


@pytest.fixture
def make_processor(tmp_path, monkeypatch) -> ProcessorFactory:
    def make(
        processor_class: type[AugiasProcessor], tables: dict[str, pd.DataFrame]
    ) -> AugiasProcessor:
        mdb = tmp_path / "export.mdb"
        mdb.touch()
        processor = processor_class(str(mdb), lambda _: None)
        # Access resolves table names case-insensitively.
        by_name = {name.upper(): df for name, df in tables.items()}
        monkeypatch.setattr(
            processor, "_get_table", lambda name: by_name.get(name.upper())
        )
        return processor

    return make
