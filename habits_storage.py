import json
from platformdirs import user_data_path

DATA_FILE_NAME = "habits.json"
DATA_DIR_NAME = "habit-tracker-tui-data"

DATA_DIR = user_data_path(DATA_DIR_NAME, ensure_exists=True)
DATA_FILE = DATA_DIR / DATA_FILE_NAME

# data saved to user data path
# /vercel/.local/share/habit-tracker-tui-data/habits.json

def create_blank_habits():
    # TODO get dates from 2 weeks before until now
    return {
        "habits":[],
        "date":{},
        "date":{},
        "...":"..."
    }

def load_habits() -> dict:
    if not DATA_FILE.exists():
        # returns blank dict, just make the file in save_habits()
        return {}

    with DATA_FILE.open("r", encoding="utf-8") as file:
        habits = json.load(file)

    if not isinstance(habits, dict):
        print("Data file not JSON object")
        return {}

    return habits

def save_habits(habits: dict) -> None:
    if not DATA_FILE.exists():
        DATA_FILE.write_text(json.dumps(habits, indent=4), encoding="utf-8")
    
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(habits, file, indent=4)

if __name__ == "__main__":
    habits = load_habits()
    print(habits)
    save_habits(habits)