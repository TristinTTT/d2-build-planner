from fastapi import FastAPI, HTTPException
from pathlib import Path
import json

app = FastAPI()
current_dir = Path(__file__).resolve().parent
class_json = current_dir/"app" / "data" / "classes.json"

with open(class_json, "r") as file:
    class_list = json.load(file)

class_data = {
    character_class["id"]: character_class
    for character_class in class_list
}
def find_class_by_id(class_id: int) -> dict | None:
    return class_data.get(class_id)

@app.get("/")
def get_root() -> str:
    return {"message": "Welcome to the Diablo II Build Planner API"}

@app.get("/classes")
def get_classes() -> dict:
    return class_data

@app.get("/classes/{class_id}")
def get_class(class_id: int) -> dict:
    character_class = find_class_by_id(class_id)

    if character_class is None:
        raise HTTPException(
            status_code=404,
            detail=f"Class with ID {class_id} not found",
        )
    return character_class


