import habits_storage
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer

class HabitTrackerApp(App):

    CSS_PATH = "style.tcss"

    def compose(self) -> ComposeResult:
        yield Header()
        yield Footer()

def main():
    habits = habits_storage.load_habits()
    
    app = HabitTrackerApp()
    app.run()

if __name__ == "__main__":
    main()