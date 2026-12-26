from pathlib import Path
import random
import tkinter as tk
from tkinter import messagebox

from i18n import BaseScreen
from serializer import (
    export_test_result_xml,
    load_binary_array,
    load_json_file,
    save_binary_array,
    save_test_result_json,
)
from sorting import bubble_sort_steps
from text_parser import parse_int_array


class WelcomeScreen(BaseScreen):
    def __init__(self, parent: tk.Widget, controller: object) -> None:
        super().__init__(parent, controller, bg="#f0f4f8")

        self._title_label = tk.Label(
            self, font=("Helvetica", 18, "bold"), bg="#f0f4f8", fg="#1e293b", pady=25
        )
        self._title_label.pack()

        btn_style = {
            "font": ("Helvetica", 13, "bold"),
            "width": 38,
            "height": 2,
            "bd": 0,
            "cursor": "hand2",
        }

        self._btn_learn = tk.Button(
            self,
            bg="#3b82f6",
            fg="white",
            command=lambda: controller.show_frame("LearningScreen"),
            **btn_style,
        )
        self._btn_learn.pack(pady=8)

        self._btn_demo = tk.Button(
            self,
            bg="#10b981",
            fg="white",
            command=lambda: controller.show_frame("DemoScreen"),
            **btn_style,
        )
        self._btn_demo.pack(pady=8)

        self._btn_test = tk.Button(
            self,
            bg="#f59e0b",
            fg="white",
            command=lambda: controller.show_frame("TestingScreen"),
            **btn_style,
        )
        self._btn_test.pack(pady=8)

        self._btn_exit = tk.Button(
            self,
            bg="#ef4444",
            fg="white",
            command=controller.exit_app,
            **btn_style,
        )
        self._btn_exit.pack(pady=(18, 8))

        self._lang_btn = tk.Button(
            self,
            font=("Helvetica", 10, "bold"),
            bg="#e2e8f0",
            fg="#1e293b",
            command=controller.toggle_language,
        )
        self._lang_btn.pack(pady=10)
        self.refresh_texts()

    def refresh_texts(self) -> None:
        tr = self._controller.translator
        self._title_label.config(text=tr.t("welcome_title"))
        self._btn_learn.config(text=tr.t("btn_learning"))
        self._btn_demo.config(text=tr.t("btn_demo"))
        self._btn_test.config(text=tr.t("btn_testing"))
        self._btn_exit.config(text=tr.t("btn_exit"))
        self._lang_btn.config(text=tr.t("btn_lang"))


class LearningScreen(BaseScreen):
    def __init__(self, parent: tk.Widget, controller: object) -> None:
        super().__init__(parent, controller, bg="#ffffff")
        lessons_path = Path(__file__).resolve().parent / "lessons.json"
        self._topics = load_json_file(lessons_path)
        self._index = 0

        self._header = tk.Label(
            self, font=("Helvetica", 16, "bold"), bg="#3b82f6", fg="white", pady=12
        )
        self._header.pack(fill="x")

        self._topic_title = tk.Label(
            self, font=("Helvetica", 14, "bold"), bg="#ffffff", fg="#1e293b", pady=12
        )
        self._topic_title.pack()

        self._text_area = tk.Text(
            self,
            font=("Helvetica", 12),
            wrap="word",
            width=78,
            height=13,
            bg="#f8fafc",
            fg="#334155",
            padx=15,
            pady=15,
        )
        self._text_area.pack(pady=8)

        nav = tk.Frame(self, bg="#ffffff")
        nav.pack(pady=8)
        tk.Button(nav, text="←", width=8, command=self._prev).grid(row=0, column=0, padx=10)
        self._page_label = tk.Label(nav, font=("Helvetica", 11), bg="#ffffff")
        self._page_label.grid(row=0, column=1, padx=10)
        tk.Button(nav, text="→", width=8, command=self._next).grid(row=0, column=2, padx=10)

        bottom = tk.Frame(self, bg="#ffffff")
        bottom.pack(pady=8)

        self._lang_btn = tk.Button(
            bottom,
            font=("Helvetica", 10, "bold"),
            bg="#e2e8f0",
            fg="#1e293b",
            command=controller.toggle_language,
        )
        self._lang_btn.grid(row=0, column=0, padx=8)

        self._back_btn = tk.Button(
            bottom,
            font=("Helvetica", 11, "bold"),
            bg="#64748b",
            fg="white",
            command=lambda: controller.show_frame("WelcomeScreen"),
        )
        self._back_btn.grid(row=0, column=1, padx=8)

        self.refresh_texts()

    def refresh_texts(self) -> None:
        tr = self._controller.translator
        self._header.config(text=tr.t("learning_header"))
        self._lang_btn.config(text=tr.t("btn_lang"))
        self._back_btn.config(text=tr.t("btn_back"))
        self._render_topic()

    def _render_topic(self) -> None:
        lang = self._controller.translator.lang
        key = lang if lang in ("ru", "en") else "ru"
        item = self._topics[self._index][key]
        self._topic_title.config(text=item["title"])
        self._text_area.config(state="normal")
        self._text_area.delete("1.0", tk.END)
        self._text_area.insert(tk.END, item["content"])
        self._text_area.config(state="disabled")
        self._page_label.config(text=f"{self._index + 1} / {len(self._topics)}")

    def _next(self) -> None:
        if self._index < len(self._topics) - 1:
            self._index += 1
            self._render_topic()

    def _prev(self) -> None:
        if self._index > 0:
            self._index -= 1
            self._render_topic()


class DemoScreen(BaseScreen):
    def __init__(self, parent: tk.Widget, controller: object) -> None:
        super().__init__(parent, controller, bg="#ffffff")
        self._bin_path = Path(__file__).resolve().parent / "default_array.bin"
        self._default_data = [65, 25, 80, 40, 95, 15, 55, 70, 30, 85]
        if not self._bin_path.exists():
            save_binary_array(self._default_data, self._bin_path)
        self._data = load_binary_array(self._bin_path)
        self._sorting = False
        self._status_mode = "ready"
        self._last_pair: tuple[int, int] | None = None

        self._header = tk.Label(
            self, font=("Helvetica", 16, "bold"), bg="#10b981", fg="white", pady=12
        )
        self._header.pack(fill="x")

        input_frame = tk.Frame(self, bg="#ffffff")
        input_frame.pack(pady=(10, 4))

        self._entry = tk.Entry(input_frame, font=("Helvetica", 11), width=36)
        self._entry.insert(0, ", ".join(str(x) for x in self._data))
        self._entry.grid(row=0, column=0, padx=4)

        self._apply_btn = tk.Button(
            input_frame,
            font=("Helvetica", 10, "bold"),
            bg="#3b82f6",
            fg="white",
            command=self._apply_array,
        )
        self._apply_btn.grid(row=0, column=1, padx=4)

        self._rand_btn = tk.Button(
            input_frame,
            font=("Helvetica", 10),
            bg="#e2e8f0",
            command=self._random_array,
        )
        self._rand_btn.grid(row=0, column=2, padx=4)

        self._canvas = tk.Canvas(self, width=740, height=260, bg="#f8fafc")
        self._canvas.pack(pady=8)

        self._status = tk.Label(
            self, font=("Helvetica", 11, "italic"), bg="#ffffff", fg="#0f172a"
        )
        self._status.pack(pady=3)

        ctrl = tk.Frame(self, bg="#ffffff")
        ctrl.pack(pady=6)

        self._start_btn = tk.Button(
            ctrl,
            font=("Helvetica", 11, "bold"),
            bg="#10b981",
            fg="white",
            command=self._start_sort,
        )
        self._start_btn.grid(row=0, column=0, padx=8)

        self._reset_btn = tk.Button(
            ctrl, font=("Helvetica", 11), command=self._reset_array
        )
        self._reset_btn.grid(row=0, column=1, padx=8)

        bottom = tk.Frame(self, bg="#ffffff")
        bottom.pack(pady=6)

        self._lang_btn = tk.Button(
            bottom,
            font=("Helvetica", 10, "bold"),
            bg="#e2e8f0",
            fg="#1e293b",
            command=controller.toggle_language,
        )
        self._lang_btn.grid(row=0, column=0, padx=8)

        self._back_btn = tk.Button(
            bottom,
            font=("Helvetica", 11, "bold"),
            bg="#64748b",
            fg="white",
            command=self._go_back,
        )
        self._back_btn.grid(row=0, column=1, padx=8)

        self._draw_bars()
        self.refresh_texts()

    def refresh_texts(self) -> None:
        tr = self._controller.translator
        self._header.config(text=tr.t("demo_header"))
        self._apply_btn.config(text=tr.t("btn_apply"))
        self._rand_btn.config(text=tr.t("btn_random"))
        self._start_btn.config(text=tr.t("btn_start_sort"))
        self._reset_btn.config(text=tr.t("btn_reset"))
        self._lang_btn.config(text=tr.t("btn_lang"))
        self._back_btn.config(text=tr.t("btn_back"))

        if self._status_mode == "ready":
            self._status.config(text=tr.t("demo_ready"))
        elif self._status_mode == "done":
            self._status.config(text=tr.t("demo_done"))
        elif self._status_mode == "comparing" and self._last_pair:
            i, j = self._last_pair
            if i < len(self._data) and j < len(self._data):
                self._status.config(
                    text=tr.t("demo_comparing", a=self._data[i], b=self._data[j])
                )

    def _apply_array(self) -> None:
        if self._sorting:
            return
        tr = self._controller.translator
        try:
            values = parse_int_array(self._entry.get())
        except ValueError:
            self._controller.logger.warning("Некорректный ввод массива: %s", self._entry.get())
            messagebox.showerror(tr.t("err_input_title"), tr.t("err_input_body"))
            return

        self._data = values
        self._status_mode = "ready"
        self._controller.logger.info("Применён пользовательский массив: %s", self._data)
        self._draw_bars()
        self.refresh_texts()

    def _random_array(self) -> None:
        if self._sorting:
            return
        self._data = [random.randint(10, 100) for _ in range(random.randint(6, 12))]
        self._entry.delete(0, tk.END)
        self._entry.insert(0, ", ".join(str(x) for x in self._data))
        self._status_mode = "ready"
        self._draw_bars()
        self.refresh_texts()

    def _reset_array(self) -> None:
        self._sorting = False
        self._data = load_binary_array(self._bin_path)
        self._entry.delete(0, tk.END)
        self._entry.insert(0, ", ".join(str(x) for x in self._data))
        self._status_mode = "ready"
        self._draw_bars()
        self.refresh_texts()

    def _draw_bars(
        self, highlight_idx: tuple[int, int] | None = None, sorted_from: int | None = None
    ) -> None:
        self._canvas.delete("all")
        n = len(self._data)
        if n == 0:
            return
        spacing = 12
        bar_width = min(52, max(24, (740 - 80 - spacing * (n - 1)) // n))
        start_x = (740 - (n * bar_width + spacing * (n - 1))) // 2

        for i, val in enumerate(self._data):
            x0 = start_x + i * (bar_width + spacing)
            y0 = 260 - (val * 2.0) - 20
            x1 = x0 + bar_width
            y1 = 240

            color = "#3b82f6"
            if sorted_from is not None and i >= sorted_from:
                color = "#10b981"
            if highlight_idx and i in highlight_idx:
                color = "#f59e0b"

            self._canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="")
            self._canvas.create_text(
                x0 + bar_width / 2, y0 - 11, text=str(val), font=("Helvetica", 10, "bold")
            )

    def _start_sort(self) -> None:
        if self._sorting or len(self._data) < 2:
            return
        self._sorting = True
        self._controller.logger.info("Запущена сортировка пузырьком")
        steps = iter(bubble_sort_steps(self._data))
        self._step_loop(steps)

    def _step_loop(self, steps: object) -> None:
        if not self._sorting:
            return
        try:
            arr, pair, sorted_from = next(steps)
        except StopIteration:
            self._sorting = False
            self._status_mode = "done"
            self._draw_bars(sorted_from=0)
            self.refresh_texts()
            return

        self._data = arr
        self._last_pair = pair
        self._draw_bars(highlight_idx=pair, sorted_from=sorted_from)
        if pair:
            self._status_mode = "comparing"
            self.refresh_texts()
        self.after(350, lambda: self._step_loop(steps))

    def _go_back(self) -> None:
        self._sorting = False
        self._controller.show_frame("WelcomeScreen")


class TestingScreen(BaseScreen):
    def __init__(self, parent: tk.Widget, controller: object) -> None:
        super().__init__(parent, controller, bg="#ffffff")
        q_path = Path(__file__).resolve().parent / "questions.json"
        self._questions = load_json_file(q_path)
        self._q_index = 0
        self._score = 0
        self._selected = tk.IntVar(value=-1)

        self._header = tk.Label(
            self, font=("Helvetica", 16, "bold"), bg="#f59e0b", fg="white", pady=12
        )
        self._header.pack(fill="x")

        self._q_label = tk.Label(
            self,
            font=("Helvetica", 13, "bold"),
            bg="#ffffff",
            fg="#1e293b",
            wraplength=730,
            justify="left",
            pady=16,
        )
        self._q_label.pack()

        self._radios: list[tk.Radiobutton] = []
        opts_frame = tk.Frame(self, bg="#ffffff")
        opts_frame.pack(pady=4, anchor="w", padx=90)
        for i in range(4):
            rb = tk.Radiobutton(
                opts_frame,
                text="",
                variable=self._selected,
                value=i,
                font=("Helvetica", 12),
                bg="#ffffff",
                pady=5,
            )
            rb.pack(anchor="w")
            self._radios.append(rb)

        self._submit_btn = tk.Button(
            self,
            font=("Helvetica", 12, "bold"),
            bg="#f59e0b",
            fg="white",
            command=self._submit,
        )
        self._submit_btn.pack(pady=14)

        bottom = tk.Frame(self, bg="#ffffff")
        bottom.pack(pady=8)

        self._lang_btn = tk.Button(
            bottom,
            font=("Helvetica", 10, "bold"),
            bg="#e2e8f0",
            fg="#1e293b",
            command=controller.toggle_language,
        )
        self._lang_btn.grid(row=0, column=0, padx=8)

        self._back_btn = tk.Button(
            bottom,
            font=("Helvetica", 11, "bold"),
            bg="#64748b",
            fg="white",
            command=lambda: controller.show_frame("WelcomeScreen"),
        )
        self._back_btn.grid(row=0, column=1, padx=8)

        self.refresh_texts()

    def refresh_texts(self) -> None:
        tr = self._controller.translator
        self._header.config(text=tr.t("test_header"))
        self._submit_btn.config(text=tr.t("btn_submit_answer"))
        self._lang_btn.config(text=tr.t("btn_lang"))
        self._back_btn.config(text=tr.t("btn_back"))
        if self._questions and self._q_index < len(self._questions):
            self._render_current_question()

    def on_show(self) -> None:
        self._q_index = 0
        self._score = 0
        self._selected.set(-1)
        self._render_current_question()

    def _render_current_question(self) -> None:
        tr = self._controller.translator
        lang = tr.lang if tr.lang in ("ru", "en") else "ru"
        item = self._questions[self._q_index][lang]
        self._q_label.config(
            text=tr.t(
                "test_question_fmt",
                current=self._q_index + 1,
                total=len(self._questions),
                question=item["q"],
            )
        )
        for i, opt in enumerate(item["options"]):
            self._radios[i].config(text=opt)

    def _submit(self) -> None:
        tr = self._controller.translator
        choice = self._selected.get()
        if choice == -1:
            messagebox.showwarning(tr.t("test_warning_title"), tr.t("test_no_choice"))
            return

        if choice == self._questions[self._q_index]["answer"]:
            self._score += 1

        self._q_index += 1
        if self._q_index < len(self._questions):
            self._selected.set(-1)
            self._render_current_question()
            return

        total = len(self._questions)
        percent = int((self._score / total) * 100)
        grade_key = (
            "grade_5"
            if percent >= 85
            else "grade_4"
            if percent >= 65
            else "grade_3"
            if percent >= 50
            else "grade_2"
        )
        base_dir = Path(__file__).resolve().parent
        save_test_result_json(self._score, total, base_dir / "last_result.json")
        export_test_result_xml(self._score, total, base_dir / "last_result.xml")
        self._controller.logger.info("Тест завершён: %d из %d", self._score, total)

        messagebox.showinfo(
            tr.t("test_result_title"),
            tr.t(
                "test_result_body",
                score=self._score,
                total=total,
                percent=percent,
                grade=tr.t(grade_key),
            ),
        )
        self._controller.show_frame("WelcomeScreen")