import json

HABITS_FILE_NAME = "habits.json"

def load_habits():
    try:
        with open(HABITS_FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("File not found")
        return {}
    
    return data

def save_habits(habits):
    try:
        with open(HABITS_FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(habits, file, indent=4)
    except FileNotFoundError:
        print("File not found")

if __name__ == "__main__":
    habits = load_habits()
    print(habits)
    save_habits(habits)