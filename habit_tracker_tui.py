from textual.app import App, ComposeResult
from textual.widgets import Header, Footer

class HabitTrackerApp(App):

    CSS_PATH = "style.tcss"

    def compose(self) -> ComposeResult:
        yield Header()
        yield Footer()

def main():
    app = HabitTrackerApp()
    app.run()

if __name__ == "__main__":
    main()