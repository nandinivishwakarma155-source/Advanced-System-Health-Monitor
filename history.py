
import json
import os
import datetime

HISTORY_FILE = "history.json"


def save_history(results):
    history = []

    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as file:
                old_data = json.load(file)

                if isinstance(old_data, list):
                    history = old_data
                elif isinstance(old_data, dict):
                    if "date" in old_data:
                        history = [old_data]
                    elif isinstance(old_data.get("history"), list):
                        history = old_data["history"]

        except (json.JSONDecodeError, OSError):
            history = []

    history.append({
        "date": str(datetime.datetime.now()),
        "results": results
    })

    history = history[-50:]

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


def show_summary():
    if not os.path.exists(HISTORY_FILE):
        print("No history found!")
        return

    with open(HISTORY_FILE, "r") as file:
        history = json.load(file)

    if isinstance(history, dict):
        if "date" in history:
            history = [history]
        else:
            history = history.get("history", [])

    print("\n===== SYSTEM HEALTH HISTORY =====")

    for entry in history:
        print("\nDate:", entry["date"])

        for result in entry["results"]:
            print(result["name"], ":", result["status"])

    print("\nTotal Runs:", len(history))
