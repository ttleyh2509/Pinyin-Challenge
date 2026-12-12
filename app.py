import tkinter as tk
from tkinter import messagebox

BG = "#F3F6FB"
CARD = "#FFFFFF"
BLUE = "#315CBB"
DARK = "#20304A"
GREEN = "#DDF4E4"
RED = "#FCE1E1"

class PinyinChallenge:
    def __init__(self, root):
        self.root = root
        self.root.title("Pinyin Challenge 2.0 — Китайский язык")
        self.root.geometry("1000x720")
        self.root.minsize(900, 650)
        self.root.configure(bg=BG)
        self.score = 0
        self.answered = set()
        self.current_section = "Главная"
        self.questions = [
            ("Какой элемент является инициалью?", ["b", "ai", "ang"], 0,
             "Инициали — согласные звуки в начале слога."),
            ("Какой элемент является финалью?", ["m", "zh", "ao"], 2,
             "Финаль — часть слога после инициали."),
            ("Сколько основных тонов в китайском языке?", ["Два", "Четыре", "Шесть"], 1,
             "В стандартном путунхуа выделяют четыре основных тона и нейтральный тон."),
            ("Какой тон обозначен знаком ā?", ["Первый", "Второй", "Третий"], 0,
             "Первый тон — ровный и высокий."),
            ("Какой тон обозначен знаком á?", ["Первый", "Второй", "Четвёртый"], 1,
             "Второй тон — восходящий."),
            ("Какой тон обозначен знаком ǎ?", ["Второй", "Третий", "Четвёртый"], 1,
             "Третий тон обычно произносится низко."),
            ("Какой тон обозначен знаком à?", ["Первый", "Третий", "Четвёртый"], 2,
             "Четвёртый тон — резкий нисходящий."),
            ("Выберите иероглиф для nǐ.", ["你", "好", "妈"], 0,
             "你 означает «ты»."),
            ("Выберите иероглиф для hǎo.", ["马", "好", "麻"], 1,
             "好 означает «хорошо»."),
            ("Как записывается иероглиф 妈 в пиньине?", ["mā", "mǎ", "mà"], 0,
             "妈 читается mā, с первым тоном.")
        ]
        self.show_home()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def header(self, subtitle):
        top = tk.Frame(self.root, bg=BLUE, padx=24, pady=18)
        top.pack(fill="x")
        tk.Label(top, text="Pinyin Challenge 2.0", bg=BLUE, fg="white",
                 font=("Arial", 24, "bold")).pack(anchor="w")
        tk.Label(top, text=subtitle, bg=BLUE, fg="white",
                 font=("Arial", 13)).pack(anchor="w", pady=(5, 0))

    def show_home(self):
        self.clear()
        self.header("Интерактивный тренажёр по китайскому языку")
        body = tk.Frame(self.root, bg=BG, padx=35, pady=30)
        body.pack(fill="both", expand=True)
        tk.Label(body, text="Добро пожаловать!", bg=BG, fg=DARK,
                 font=("Arial", 25, "bold")).pack(pady=(15, 8))
        tk.Label(body, text="Повторите инициали, финали, четыре тона и базовые иероглифы.",
                 bg=BG, fg=DARK, font=("Arial", 15), wraplength=800).pack(pady=8)
        self.make_button(body, "Изучить инициали и финали", self.show_reference).pack(pady=9, ipadx=20, ipady=7)
        self.make_button(body, "Тренировка: 10 вопросов", self.start_quiz).pack(pady=9, ipadx=20, ipady=7)
        self.make_button(body, "Результаты", self.show_results).pack(pady=9, ipadx=20, ipady=7)
        tk.Label(body, text="Для начинающих изучать китайский язык",
                 bg=BG, fg="#61708A", font=("Arial", 12)).pack(side="bottom", pady=15)

    def make_button(self, parent, text, command):
        return tk.Button(parent, text=text, command=command, bg=BLUE, fg="white",
                         activebackground="#244995", activeforeground="white",
                         font=("Arial", 15, "bold"), relief="flat", cursor="hand2",
                         padx=18, pady=10)

    def show_reference(self):
        self.clear()
        self.header("Краткая справка")
        frame = tk.Frame(self.root, bg=CARD, padx=30, pady=24)
        frame.pack(fill="both", expand=True, padx=30, pady=25)
        text = (
            "СТРОЕНИЕ СЛОГА\n\n"
            "Китайский слог обычно включает инициаль, финаль и тон. "
            "Некоторые слоги начинаются без явно записанной инициали.\n\n"
            "ИНИЦИАЛИ\n"
            "Согласные в начале слога: b, p, m, f, d, t, n, l, g, k, h, "
            "j, q, x, zh, ch, sh, r, z, c, s.\n\n"
            "ФИНАЛИ\n"
            "Гласная или сочетание гласных и конечных носовых звуков: "
            "a, o, e, ai, ei, ao, ou, an, en, ang, eng, ong.\n\n"
            "ЧЕТЫРЕ ОСНОВНЫХ ТОНА\n"
            "mā — первый тон: высокий и ровный.\n"
            "má — второй тон: восходящий.\n"
            "mǎ — третий тон: низкий, с возможным подъёмом.\n"
            "mà — четвёртый тон: резкий нисходящий.\n\n"
            "ПРИМЕРЫ\n"
            "妈 mā — мама; 麻 má — конопля; 马 mǎ — лошадь; 骂 mà — ругать.\n"
            "你 nǐ — ты; 好 hǎo — хорошо."
        )
        tk.Label(frame, text=text, bg=CARD, fg=DARK, justify="left",
                 anchor="nw", font=("Arial", 15), wraplength=850).pack(fill="both", expand=True)
        self.make_button(self.root, "Вернуться на главную", self.show_home).pack(pady=(0, 20))

    def start_quiz(self):
        self.score = 0
        self.answered = set()
        self.index = 0
        self.show_question()

    def show_question(self):
        self.clear()
        q, options, correct, explanation = self.questions[self.index]
        self.header(f"Проверка знаний • Вопрос {self.index + 1} из {len(self.questions)}")
        area = tk.Frame(self.root, bg=BG, padx=35, pady=25)
        area.pack(fill="both", expand=True)
        tk.Label(area, text=q, bg=BG, fg=DARK, font=("Arial", 20, "bold"),
                 wraplength=850).pack(pady=(20, 25))
        self.choice = tk.IntVar(value=-1)
        for i, option in enumerate(options):
            rb = tk.Radiobutton(area, text=option, variable=self.choice, value=i,
                                bg=CARD, fg=DARK, selectcolor="#DCE7FF",
                                activebackground=CARD, font=("Arial", 17),
                                padx=15, pady=12, anchor="w")
            rb.pack(fill="x", pady=6)
        self.feedback = tk.Label(area, text="", bg=BG, fg=DARK,
                                 font=("Arial", 14), wraplength=850)
        self.feedback.pack(pady=18)
        self.make_button(area, "Проверить ответ", self.check_answer).pack(pady=8)
        self.make_button(area, "На главную", self.show_home).pack(pady=8)
        self.progress = tk.Label(area, text=f"Баллы: {self.score}",
                                  bg=BG, fg=BLUE, font=("Arial", 14, "bold"))
        self.progress.pack(pady=8)

    def check_answer(self):
        if self.index in self.answered:
            return
        selected = self.choice.get()
        if selected < 0:
            messagebox.showinfo("Выберите ответ", "Сначала выберите один вариант.")
            return
        q, options, correct, explanation = self.questions[self.index]
        self.answered.add(self.index)
        if selected == correct:
            self.score += 1
            self.feedback.config(text="Верно! " + explanation, bg=GREEN, fg="#176B35")
        else:
            self.feedback.config(text=f"Неверно. Правильный ответ: {options[correct]}. {explanation}",
                                 bg=RED, fg="#9B2525")
        self.progress.config(text=f"Баллы: {self.score}")
        next_text = "Завершить тест" if self.index == len(self.questions) - 1 else "Следующий вопрос"
        self.make_button(self.root, next_text, self.next_question).pack(pady=(0, 18))

    def next_question(self):
        if self.index < len(self.questions) - 1:
            self.index += 1
            self.show_question()
        else:
            self.show_results()

    def show_results(self):
        self.clear()
        self.header("Результаты обучения")
        frame = tk.Frame(self.root, bg=BG, padx=30, pady=40)
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text=f"Ваш результат: {self.score} из 10",
                 bg=BG, fg=DARK, font=("Arial", 27, "bold")).pack(pady=25)
        if self.score >= 8:
            message = "Отличный результат! Вы хорошо усвоили материал."
        elif self.score >= 5:
            message = "Хорошая работа! Повторите темы, в которых были ошибки."
        else:
            message = "Рекомендуем ещё раз изучить справочный материал и пройти тест."
        tk.Label(frame, text=message, bg=BG, fg=DARK,
                 font=("Arial", 16), wraplength=800).pack(pady=15)
        self.make_button(frame, "Пройти тест заново", self.start_quiz).pack(pady=10)
        self.make_button(frame, "На главную", self.show_home).pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = PinyinChallenge(root)
    root.mainloop()
