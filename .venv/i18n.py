from abc import ABC, abstractmethod
import json
from pathlib import Path
import tkinter as tk


class Translator:
    """Загружает словари локализации ru.json / en.json и выдаёт строки по ключу."""

    def __init__(self, base_dir: Path, lang: str = "ru") -> None:
        self._base_dir = base_dir
        self._lang = lang
        self._messages: dict[str, str] = {}
        self.set_language(lang)

    @property
    def lang(self) -> str:
        return self._lang

    def set_language(self, lang: str) -> None:
        target = lang if lang in ("ru", "en") else "ru"
        file_path = self._base_dir / f"{target}.json"
        if file_path.exists():
            self._messages = json.loads(file_path.read_text(encoding="utf-8"))
        self._lang = target

    def t(self, key: str, **kwargs: object) -> str:
        template = self._messages.get(key, key)
        return template.format(**kwargs) if kwargs else template


class BaseScreen(tk.Frame, ABC):
    """Абстрактный базовый экран: задаёт единый интерфейс обновления текста."""

    def __init__(self, parent: tk.Widget, controller: object, bg: str = "#ffffff") -> None:
        super().__init__(parent, bg=bg)
        self._controller = controller

    @abstractmethod
    def refresh_texts(self) -> None:
        """Обновляет надписи экрана при смене языка."""