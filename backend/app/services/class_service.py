from pathlib import Path
import json

app_dir = Path(__file__).resolve().parent.parent
class_json = app_dir/ "data" / "classes.json"

with open(class_json, "r", encoding="utf-8") as file:
    class_list = json.load(file)

class_data: dict[int,dict] = {
    character_class["id"]: character_class
    for character_class in class_list
}

def find_class_by_id(class_id: int) -> dict | None:
    return class_data.get(class_id)

def get_all_classes() -> list[dict]:
    return list(class_data.values())