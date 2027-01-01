import habits_storage
from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.widgets import Header, Footer, Label, Button

class HabitController(HorizontalGroup):

    def __init__(self, habit_name: str) -> None:
        self.habit_name = habit_name
        super().__init__()
    
    def compose(self) -> ComposeResult:
        yield Label(self.habit_name)
        # is seperate ids necessary?
        yield Button("NONE", variant="default", id="none")
        yield Button("HALF", variant="warning", id="half")
        yield Button("FULL", variant="success", id="full")
        yield Button("DELETE", variant="error", id="delete")

class HabitTrackerApp(App):

    BINDINGS = [("n", "new_habit", "New habit")]

    CSS_PATH = "style.tcss"

    def compose(self) -> ComposeResult:
        yield Header()
        yield Footer()
        yield VerticalScroll(
            HabitController("stay hydrated dummy"), 
            HabitController("chill out"), 
            HabitController("code something for hack club!"),
            id="habit-controllers"
        )
    
    # TODO let user input new habits
    def action_new_habit(self) -> None:
        self.query_one("#habit-controllers").mount(HabitController("new habit"))
    
    # to override annoying popup
    def action_help_quit(self) -> None:
        self.exit()

def main():
    habits = habits_storage.load_habits()

    app = HabitTrackerApp()
    app.run()

if __name__ == "__main__":
    main()