from pathlib import Path
import pytest

from serializer import (
    export_test_result_xml,
    load_binary_array,
    save_binary_array,
    save_test_result_json,
)
from sorting import bubble_sort_steps
from text_parser import parse_int_array


def test_bubble_sort_steps():
    steps = list(bubble_sort_steps([30, 10, 20]))
    final_arr, pair, sorted_from = steps[-1]
    assert final_arr == [10, 20, 30]
    assert pair is None
    assert sorted_from == 0


def test_parse_int_array_valid():
    assert parse_int_array("10, 20 30; 40") == [10, 20, 30, 40]


@pytest.mark.parametrize("bad", ["", "abc", "5", "10, 150"])
def test_parse_int_array_invalid(bad: str):
    with pytest.raises(ValueError):
        parse_int_array(bad)


def test_serializers(tmp_path: Path):
    bin_file = tmp_path / "arr.bin"
    save_binary_array([1, 2, 3], bin_file)
    assert load_binary_array(bin_file) == [1, 2, 3]

    json_file = tmp_path / "res.json"
    save_test_result_json(4, 5, json_file)
    assert '"score": 4' in json_file.read_text(encoding="utf-8")

    xml_file = tmp_path / "res.xml"
    export_test_result_xml(4, 5, xml_file)
    assert "<score>4</score>" in xml_file.read_text(encoding="utf-8")