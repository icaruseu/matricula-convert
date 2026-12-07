"""Synthetic Augias export tables with the column names of real exports."""

from typing import Any

import pandas as pd


def table(columns: list[str], rows: list[dict[str, Any]]) -> pd.DataFrame:
    """Build a table the way the ODBC reader does: tuples with None for NULL."""
    return pd.DataFrame.from_records(
        [tuple(row.get(column) for column in columns) for row in rows],
        columns=columns,
    )


X_PARISH_COLUMNS = [
    "B_ID",
    "B_NAME",
    "B_INTABK",
    "B_UMFANG",
    "B_IAVORGAENGER",
    "B_NACHFOLGER",
    "B_PROVENIENZ",
    "B_VORWORT",
    "B_BEMERKUNGEN",
]
X_REGISTER_COLUMNS = [
    "OB_ID",
    "B_ID",
    "OB_F2",
    "OB_F3",
    "OB_F16",
    "OB_F20",
    "OB_F21",
    "OB_F23",
    "OB_F24",
    "OB_F30",
    "OB_F31",
]
X_IMAGE_COLUMNS = ["IM_ID", "IM_NAME", "IM_PFAD", "IM_DATEINAME", "CHILD_ID"]


def x_parish(b_id: int = 1, **fields: Any) -> dict[str, Any]:
    return {
        "B_ID": b_id,
        "B_NAME": "Neudorf St. Anna (Beispiel)",
        "B_INTABK": "100.NeuAnn01-01",
    } | fields


def x_register(ob_id: int, title: str = "Taufen", **fields: Any) -> dict[str, Any]:
    return {
        "OB_ID": ob_id,
        "B_ID": 1,
        "OB_F2": f"D1_{ob_id:03}",
        "OB_F3": "1800 - 1850",
        "OB_F20": title,
        "OB_F30": 18000101.0,
        "OB_F31": 18501231.0,
    } | fields


def x_image(im_id: int, child_id: int, folder: str, file_name: str) -> dict[str, Any]:
    return {
        "IM_ID": im_id,
        "IM_NAME": file_name.rsplit(".", 1)[0],
        "IM_PFAD": f"{folder}\\{file_name}",
        "IM_DATEINAME": file_name,
        "CHILD_ID": child_id,
    }


def x_export(
    version: int = 10006,
    parishes: list[dict[str, Any]] | None = None,
    registers: list[dict[str, Any]] | None = None,
    images: list[dict[str, Any]] | None = None,
) -> dict[str, pd.DataFrame]:
    return {
        "DB_VERSION": table(["ID", "VERSION"], [{"ID": 1, "VERSION": version}]),
        "M_BESTAENDE": table(X_PARISH_COLUMNS, parishes or [x_parish()]),
        "M_OBJEKTE1": table(X_REGISTER_COLUMNS, registers or []),
        "M_BILDER": table(X_IMAGE_COLUMNS, images or []),
    }


def augias_9_2_export(
    version: int = 920,
    registers: list[dict[str, Any]] | None = None,
    images: list[dict[str, Any]] | None = None,
) -> dict[str, pd.DataFrame]:
    return {
        "Version": table(["Version"], [{"Version": version}]),
        "M_Bestaende": table(
            [
                "B_ID",
                "B_Name",
                "B_intAbk",
                "B_Umfang",
                "B_IAvorgaenger",
                "B_Nachfolger",
                "B_Provenienz",
                "B_Vorwort",
                "B_Bemerkungen",
            ],
            [{"B_ID": 1, "B_Name": "Altdorf St. Peter", "B_intAbk": "AltPet"}],
        ),
        "M_Objekte1": table(
            [
                "Ob_ID",
                "B_ID",
                "Ob_f2",
                "Ob_f3",
                "Ob_f16",
                "Ob_f20",
                "Ob_f21",
                "Ob_f23",
                "Ob_f24",
                "Ob_f30",
                "Ob_f31",
            ],
            registers or [],
        ),
        "M_Bilder": table(
            ["IM_Id", "IM_Name", "IM_Pfad", "IM_Dateiname", "Ob_Id"], images or []
        ),
    }
