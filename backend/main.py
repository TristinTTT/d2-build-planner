from fastapi import FastAPI
from pathlib import Path
import json

app = FastAPI()
current_dir = Path(__file__).resolve().parent
class_json = current_dir/"app/data/classes.json"

with open(class_json, "r") as file:
    class_data = json.load(file)


@app.get("/")
def get_root():
    return {"message": "Welcome to the Diablo II Build Planner API"}

@app.get("/classes")
def get_classes():
    return class_data


