import os
import sys
import subprocess
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from services.gesture_service import (
    load_gestures,
    add_gesture,
    delete_gesture
)
from services.model_service import (
    list_models,
    select_model
)

app = FastAPI()

# ---------------- CORS ----------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- GLOBAL ENGINE PROCESS ----------------

engine_process = None

# ---------------- GESTURES ----------------

@app.get("/gestures")
def get_gestures():
    return load_gestures()


@app.post("/gestures/add")
def add_new_gesture(data: dict):
    add_gesture(data["name"], data["action"])
    return {"status": "added"}


@app.post("/gestures/delete")
def delete_existing_gesture(data: dict):
    delete_gesture(data["name"])
    return {"status": "deleted"}


# ---------------- DATASET STATS ----------------

@app.get("/dataset_stats")
def dataset_stats():
    stats = {}
    base_path = os.path.join(os.path.dirname(__file__), "dataset")

    if not os.path.exists(base_path):
        return stats

    for gesture in os.listdir(base_path):
        folder = os.path.join(base_path, gesture)
        if os.path.isdir(folder):
            stats[gesture] = len(os.listdir(folder))

    return stats


# ---------------- MODELS ----------------

@app.get("/models")
def get_models():
    return list_models()


@app.post("/models/select")
def change_model(data: dict):
    select_model(data["path"])
    return {"status": "model switched"}


# ---------------- ENGINE CONTROL ----------------

@app.post("/engine/start")
def start_engine():
    global engine_process

    if engine_process is None:

        base_dir = os.path.dirname(os.path.abspath(__file__))

        engine_process = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "core.gesture_engine"
            ],
            cwd=base_dir,
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )

        return {"status": "started"}

    return {"status": "already running"}


@app.post("/engine/stop")
def stop_engine():
    global engine_process

    if engine_process:
        engine_process.terminate()
        engine_process = None
        return {"status": "stopped"}

    return {"status": "not running"}
