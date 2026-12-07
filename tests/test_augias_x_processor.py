import pytest
from exports import x_export, x_image, x_parish, x_register

from modules.processors.augias_x_processor import AugiasXProcessor


def process(make_processor, **export):
    processor = make_processor(AugiasXProcessor, x_export(**export))
    data = processor.try_process("bistum")
    assert data is not None
    return data


@pytest.mark.parametrize("version", [10004, 10005, 10006])
def test_accepts_known_versions(make_processor, version):
    processor = make_processor(AugiasXProcessor, x_export(version=version))
    assert processor.can_process()


@pytest.mark.parametrize("version", [920, 10003, 10007])
def test_rejects_other_versions(make_processor, version):
    processor = make_processor(AugiasXProcessor, x_export(version=version))
    assert not processor.can_process()


@pytest.mark.parametrize(
    ("title", "register_type"),
    [
        ("Taufen", "Taufen"),
        ("Heiraten", "Trauungen"),
        ("Beerdigungen", "Sterben"),
        ("Reformiert Beerdigungen", "Sterben"),
        ("Taufen, Trauungen, Beerdigungen", "Sterben - Taufen - Trauungen"),
        ("Index zu den Beerdigungen", "Index - Sterben"),
        ("Firmlinge", "Firmlinge"),
    ],
)
def test_register_type_from_title(make_processor, title, register_type):
    data = process(make_processor, registers=[x_register(1, title)])
    assert data.registers[0].register_type == register_type


def test_title_is_trimmed(make_processor):
    data = process(make_processor, registers=[x_register(1, " Firmlinge ")])
    register = data.registers[0]
    assert register.title == "Firmlinge"
    assert register.register_type == "Firmlinge"


def test_empty_memo_fields_become_none(make_processor):
    data = process(
        make_processor,
        parishes=[
            x_parish(1, B_VORWORT="1650 - 1900"),
            x_parish(2, B_NAME="Zweite Pfarrei", B_VORWORT=None),
        ],
        registers=[
            x_register(1, OB_F21="Abschrift", OB_F24=None),
            x_register(2, OB_F21=None, OB_F24="Lücken"),
        ],
    )
    assert [p.date_range for p in data.parishes] == ["<p>1650 - 1900</p>", None]
    assert [r.description for r in data.registers] == ["<p>Abschrift</p>", None]
    assert [r.comment for r in data.registers] == [None, "<p>Lücken</p>"]


def test_dates_from_numeric_fields(make_processor):
    data = process(
        make_processor,
        registers=[x_register(1, OB_F30=16470101.0, OB_F31=None)],
    )
    assert data.registers[0].date_start == "1647-01-01"
    assert data.registers[0].date_end is None


def test_parish_fields(make_processor):
    data = process(
        make_processor,
        parishes=[
            x_parish(B_NAME="Groß Neudorf St. Anna (Beispiel)", B_UMFANG="52.5, 7.25")
        ],
        registers=[x_register(1)],
    )
    parish = data.parishes[0]
    assert parish.identifier == "gross-neudorf-st-anna-beispiel"
    assert parish.matricula_identifier == "100.NeuAnn01-01"
    assert parish.location == "SRID=4326;POINT (7.25 52.5)"
    assert parish.diocese == '["bistum"]'


def test_registers_belong_to_their_parish(make_processor):
    data = process(
        make_processor,
        parishes=[x_parish(1), x_parish(2, B_NAME="Altdorf")],
        registers=[x_register(10, B_ID=2), x_register(20, B_ID=1)],
    )
    parishes_by_register = {r.identifier: r.parish for r in data.registers}
    assert parishes_by_register == {
        20: '["bistum", "neudorf-st-anna-beispiel", true]',
        10: '["bistum", "altdorf", true]',
    }


def test_images_link_to_register_by_child_id(make_processor):
    folder = "S:\\Matricula\\Neudorf.NeuAnn01-01\\Taufen\\NeuAnn_D001_Tauf-1800-1850"
    data = process(
        make_processor,
        registers=[x_register(1), x_register(2)],
        images=[
            x_image(101, 1, folder, "NeuAnn_D001_Tauf-1800_001.jpg"),
            x_image(102, 1, folder, "NeuAnn_D001_Tauf-1800_002.jpg"),
        ],
    )
    first, second = data.registers
    assert first.image_dir_path == folder + "\\"
    assert second.image_dir_path is None
    assert [image.label for image in data.images] == [
        "NeuAnn_D001_Tauf-1800_001",
        "NeuAnn_D001_Tauf-1800_002",
    ]
    assert {image.register for image in data.images} == {
        '["bistum", "neudorf-st-anna-beispiel", true, "D1_001"]'
    }


def test_images_follow_augias_id_order(make_processor):
    folder = "S:\\Matricula\\Neudorf.NeuAnn01-01\\Taufen\\NeuAnn_D001"
    data = process(
        make_processor,
        registers=[x_register(1)],
        images=[
            x_image(302, 1, folder, "b.jpg"),
            x_image(301, 1, folder, "c.jpg"),
            x_image(303, 1, folder, "a.jpg"),
        ],
    )
    assert [image.file_path.rsplit("\\", 1)[1] for image in data.images] == [
        "c.jpg",
        "b.jpg",
        "a.jpg",
    ]
