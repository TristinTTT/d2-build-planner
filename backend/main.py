from fastapi import FastAPI
from app.routers import classes, skills, builds
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(classes.router)
app.include_router(skills.router)
app.include_router(builds.router)

@app.get("/")
def get_root() -> dict:
    return {"message": "Welcome to the Diablo II Build Planner API"}




