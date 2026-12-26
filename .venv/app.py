from pathlib import Path
import tkinter as tk
from tkinter import messagebox

from i18n import Translator
from logger_setup import setup_logging
from screens import DemoScreen, LearningScreen, TestingScreen, WelcomeScreen


class EducationalApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.base_dir = Path(__file__).resolve().parent
        self.logger = setup_logging(self.base_dir)
        self.translator = Translator(self.base_dir, lang="ru")

        self.title("Курсовой проект: Обучающе-тестирующий комплекс")
        self.geometry("820x600")
        self.resizable(False, False)

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        self.frames = {}
        for screen_cls in (WelcomeScreen, LearningScreen, DemoScreen, TestingScreen):
            frame = screen_cls(parent=container, controller=self)
            self.frames[screen_cls.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.logger.info("Приложение запущено")
        self.show_frame("WelcomeScreen")

    def show_frame(self, page_name: str) -> None:
        self.logger.info("Открыт экран: %s", page_name)
        frame = self.frames[page_name]
        frame.refresh_texts()
        if hasattr(frame, "on_show"):
            frame.on_show()
        frame.tkraise()

    def toggle_language(self) -> None:
        next_lang = "en" if self.translator.lang == "ru" else "ru"
        self.translator.set_language(next_lang)
        self.logger.info("Сменён язык интерфейса на: %s", next_lang)
        for frame in self.frames.values():
            frame.refresh_texts()

    def exit_app(self) -> None:
        title = self.translator.t("exit_title")
        message = self.translator.t("exit_confirm")
        if messagebox.askokcancel(title, message):
            self.logger.info("Выход из программы")
            self.destroy()


def main() -> None:
    app = EducationalApp()
    app.mainloop()


if __name__ == "__main__":
    main()