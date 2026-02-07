import json
import os

def load_json(file_name, default=None):
    if default is None:
        default = []

    if not os.path.exists(file_name):
        with open(file_name, "w") as f:
            json.dump(default, f)

    with open(file_name, "r") as f:
        return json.load(f)

def save_json(file_name, data):
    with open(file_name, "w") as f:
        json.dump(data, f, indent=4)
