import json
import os

FILE_PATH = "data/expenses.json"

def save_data(expenses):
    try:
        with open(FILE_PATH, "w") as f:
            json.dump(expenses, f, indent=4)
    except Exception as e:
        print("Error saving file:", e)

def load_data():
    try:
        if not os.path.exists(FILE_PATH):
            return []
        with open(FILE_PATH, "r") as f:
            return json.load(f)
    except Exception as e:
        print("Error loading file:", e)
        return []