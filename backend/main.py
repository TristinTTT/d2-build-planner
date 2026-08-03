from fastapi import FastAPI
from app.routers import classes, skills


app = FastAPI()
app.include_router(classes.router)
app.include_router(skills.router)

@app.get("/")
def get_root() -> dict:
    return {"message": "Welcome to the Diablo II Build Planner API"}




