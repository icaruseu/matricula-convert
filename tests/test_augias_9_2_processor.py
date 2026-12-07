import pytest
from exports import augias_9_2_export

from modules.processors.augias_9_2_processor import Augias92Processor


def test_accepts_version_920(make_processor):
    processor = make_processor(Augias92Processor, augias_9_2_export())
    assert processor.can_process()


@pytest.mark.parametrize("version", [910, 10006])
def test_rejects_other_versions(make_processor, version):
    processor = make_processor(Augias92Processor, augias_9_2_export(version=version))
    assert not processor.can_process()


def test_images_link_to_register_by_ob_id(make_processor):
    folder = "D:\\Scans\\AltPet\\Buch 1"
    export = augias_9_2_export(
        registers=[
            {
                "Ob_ID": 7,
                "B_ID": 1,
                "Ob_f2": "Buch 1",
                "Ob_f20": "Taufbuch",
                "Ob_f30": 17000101.0,
                "Ob_f31": 17501231.0,
            }
        ],
        images=[
            {
                "IM_Id": 1,
                "IM_Name": "Buch1_001",
                "IM_Pfad": f"{folder}\\Buch1_001.jpg",
                "IM_Dateiname": "Buch1_001.jpg",
                "Ob_Id": 7,
            }
        ],
    )
    data = make_processor(Augias92Processor, export).try_process("bistum")
    assert data is not None
    register = data.registers[0]
    assert register.register_type == "Taufen"
    assert register.image_dir_path == folder + "\\"
    assert [image.register for image in data.images] == [
        '["bistum", "altdorf-st-peter", true, "Buch 1"]'
    ]
