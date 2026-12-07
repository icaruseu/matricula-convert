import csv

from exports import x_export, x_image, x_register

from modules.processors.augias_x_processor import AugiasXProcessor
from modules.writers.csv_writer import CSVWriter


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def test_writes_matricula_import_files(make_processor, tmp_path):
    folder = "S:\\Matricula\\Neudorf.NeuAnn01-01\\Taufen\\NeuAnn_D001"
    export = x_export(
        registers=[x_register(1)],
        images=[x_image(1, 1, folder, "NeuAnn_D001_001.jpg")],
    )
    data = make_processor(AugiasXProcessor, export).try_process("bistum")
    assert data is not None
    out = tmp_path / "out"
    out.mkdir()

    CSVWriter(str(out)).write(data)

    parishes = read_rows(out / "parishes.csv")
    registers = read_rows(out / "registers.csv")
    images = read_rows(out / "images.csv")
    assert parishes[0] == [
        "model",
        "pk",
        "is_test",
        "identifier",
        "title",
        "diocese",
        "matricula_identifier",
        "location",
        "parish_church_link",
        "parish_church",
        "image_url",
        "image_source",
        "date_range",
        "description",
        "date_start",
        "date_end",
    ]
    assert registers[0] == [
        "model",
        "pk",
        "identifier",
        "title",
        "type",
        "description",
        "comment",
        "archival_identifier",
        "storage_location",
        "microfilm_identifier",
        "date_range",
        "date_start",
        "date_end",
        "parish",
        "image_dir_path",
        "ordering",
    ]
    assert images == [
        ["model", "pk", "parish", "register", "file_path", "label", "order"],
        [
            "parish.image",
            "",
            '["bistum", "neudorf-st-anna-beispiel", true]',
            '["bistum", "neudorf-st-anna-beispiel", true, "D1_001"]',
            f"{folder}\\NeuAnn_D001_001.jpg",
            "NeuAnn_D001_001",
            "",
        ],
    ]
    assert len(parishes) == 2
    assert len(registers) == 2
