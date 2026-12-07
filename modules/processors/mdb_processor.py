from abc import ABC
from typing import Any, override

import pandas as pd

from modules.logger import Logger
from modules.models.percent import PercentChangeHandler
from modules.processors.base_processor import BaseProcessor

log = Logger()

drivers = [
    "Microsoft Access Driver (*.mdb, *.accdb)",
    "Microsoft Access Driver (*.mdb)",
]


class MDBProcessor(BaseProcessor, ABC):
    @override
    def __init__(self, input_file: str, on_progress: PercentChangeHandler):
        super().__init__(input_file, on_progress)
        if not input_file.endswith(".mdb") and not input_file.endswith(".accdb"):
            raise ValueError("Input file must be an MS Access file (*.mdb, *.accdb)")
        self.connection: Any = None

    def _connect(self) -> Any:
        # pypyodbc raises on import where no ODBC driver manager is
        # installed, so it loads only when the first table is read.
        import pypyodbc

        pypyodbc.lowercase = False
        for driver in drivers:
            try:
                log.debug(f"Trying driver: {driver}")
                connection_str = f"Driver={{{driver}}};DBQ={self.input_file};"
                connection = pypyodbc.connect(connection_str)
                log.debug(f"Connected successfully using driver: {driver}")
                return connection
            except pypyodbc.Error as e:
                log.debug(f"Failed to connect with driver: {driver}. Error: {e}")
        raise ValueError(
            "No suitable driver found or unable to establish a connection."
        )

    def _get_table(self, table: str) -> pd.DataFrame | None:
        if self.connection is None:
            self.connection = self._connect()
        import pypyodbc

        try:
            cursor = self.connection.cursor()
            log.debug(f"Reading table: {table}")
            query = f"SELECT * FROM [{table}]"
            cursor.execute(query)
            columns = [column[0] for column in cursor.description]
            rows = cursor.fetchall()
            return pd.DataFrame.from_records(rows, columns=columns)
        except pypyodbc.Error as e:
            log.debug(f"Error reading table: {table}. Error: {e}")
            return None
