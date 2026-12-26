import json
import pickle
import xml.etree.ElementTree as ET
from pathlib import Path


def save_binary_array(values: list[int], path: Path) -> None:
    with path.open("wb") as file:
        pickle.dump(values, file, protocol=pickle.HIGHEST_PROTOCOL)


def load_binary_array(path: Path) -> list[int]:
    with path.open("rb") as file:
        data = pickle.load(file)
    return [int(item) for item in data]


def load_json_file(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def save_test_result_json(score: int, total: int, path: Path) -> None:
    payload = {"score": score, "total": total}
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def export_test_result_xml(score: int, total: int, path: Path) -> None:
    root = ET.Element("test_result")
    ET.SubElement(root, "score").text = str(score)
    ET.SubElement(root, "total").text = str(total)
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(path, encoding="utf-8", xml_declaration=True)