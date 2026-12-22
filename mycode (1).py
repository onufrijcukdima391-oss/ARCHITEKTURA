
import tkinter as tk
from tkinter import ttk, messagebox, colorchooser
import json
from pathlib import Path

# =========================
# ARCHITECT — SETTINGS
# =========================

BG = "#101722"
PANEL = "#192635"
PANEL2 = "#243447"
GOLD = "#d7ad63"
WHITE = "#f1f3f5"
MUTED = "#9aa8b8"

DATA_FILE = Path(__file__).with_name("architect_data.json")

STYLES = [
    ("Античність", "Колони, симетрія, фронтони та гармонійні пропорції."),
    ("Романський стиль", "Масивні стіни, напівкруглі арки та невеликі вікна."),
    ("Готика", "Стрілчасті арки, високі склепіння та вітражі."),
    ("Ренесанс", "Симетрія, пропорції та повернення до античних форм."),
    ("Бароко", "Пишний декор, складні форми та театральність."),
    ("Класицизм", "Стриманість, порядок і геометрична гармонія."),
    ("Ар-нуво", "Плавні лінії, рослинні мотиви та декоративність."),
    ("Ар-деко", "Геометрія, ступінчасті форми та контрастні матеріали."),
    ("Баухаус", "Функціональність, простота та мінімум декору."),
    ("Модернізм", "Нові матеріали, відкриті плани та функціональність."),
    ("Бруталізм", "Виразний бетон і масивні архітектурні об'єми."),
    ("Постмодернізм", "Поєднання історичних форм і сучасних ідей."),
    ("Хай-тек", "Скло, метал та інженерні конструкції."),
    ("Мінімалізм", "Чисті площини, прості форми та світло."),
    ("Органічна архітектура", "Будівлі, інтегровані в природне середовище.")
]

BUILDINGS = [
    ("Парфенон", "Афіни, Греція", "Античність",
     "Відомий храм із доричними колонами та гармонійними пропорціями."),
    ("Колізей", "Рим, Італія", "Давній Рим",
     "Величезний амфітеатр із системою арок."),
    ("Собор Паризької Богоматері", "Париж", "Готика",
     "Відомий стрілчастими арками та вітражами."),
    ("Тадж-Махал", "Агра, Індія", "Могольська архітектура",
     "Мармуровий мавзолей із симетричною композицією."),
    ("Палац Версаль", "Франція", "Бароко",
     "Відомий розкішними інтер'єрами та садами."),
    ("Вілла Савой", "Пуассі, Франція", "Модернізм",
     "Важливий приклад модерністської архітектури."),
    ("Будинок над водоспадом", "США", "Органічна архітектура",
     "Будинок Френка Ллойда Райта серед природного ландшафту."),
    ("Центр Помпіду", "Париж", "Хай-тек",
     "Інженерні комунікації винесені на зовнішній фасад."),
    ("Оперний театр Сіднея", "Австралія", "Сучасна архітектура",
     "Відомий оболонками, схожими на вітрила."),
    ("Бурдж-Халіфа", "Дубай", "Сучасна архітектура",
     "Одна з найвідоміших надвисоких будівель світу.")
]

LESSONS = [
    ("Основи архітектури",
     "Архітектура поєднує мистецтво, інженерію та потреби людей.\n\n"
     "Під час проєктування враховують призначення будівлі, ділянку, "
     "клімат, матеріали та конструкції.\n\n"
     "Основні поняття: функція, форма, масштаб, пропорції та композиція."),

    ("Архітектурна композиція",
     "Композиція — це організація частин будівлі в цілісну систему.\n\n"
     "Баланс може бути симетричним або асиметричним.\n"
     "Ритм створюється повторенням вікон, колон та інших елементів.\n"
     "Акцент привертає увагу до головної частини споруди."),

    ("Форма та об'єм",
     "Архітектурна форма складається з геометричних об'ємів.\n\n"
     "Куб, призма, циліндр і сфера можуть поєднуватися "
     "та створювати складні композиції.\n\n"
     "Світло й тінь допомагають сприймати форму."),

    ("Проєктування фасадів",
     "Фасад — зовнішня площина будівлі.\n\n"
     "Під час його створення важливо враховувати пропорції "
     "вікон, дверей, поверхів, матеріалів і кольорів.\n\n"
     "Фасад може бути симетричним або асиметричним."),

    ("Будівельні матеріали",
     "Основні матеріали: дерево, цегла, камінь, бетон, сталь і скло.\n\n"
     "Матеріал впливає на міцність, теплоізоляцію, вигляд і вартість.\n\n"
     "Важливо враховувати довговічність та екологічність."),

    ("Міське середовище",
     "Будівля є частиною вулиці, кварталу та міста.\n\n"
     "Архітектор аналізує рух людей, транспорт, доступність, "
     "зелені зони, шум і масштаб сусідніх споруд.")
]

QUESTIONS = [
    ("Який елемент характерний для готики?",
     ["Стрілчаста арка", "Плоский дах", "Скляна стіна"], 0),

    ("Яка головна ідея Баухаусу?",
     ["Надмірний декор", "Функціональність", "Складні орнаменти"], 1),

    ("Що таке фасад?",
     ["План фундаменту", "Зовнішня площина будівлі", "Сходи"], 1),

    ("Який матеріал характерний для бруталізму?",
     ["Бетон", "Папір", "Тканина"], 0),

    ("Що означає симетрія?",
     ["Випадковість", "Врівноважені відповідні частини", "Хаос"], 1),

    ("Який стиль відомий геометричними формами?",
     ["Ар-деко", "Готика", "Романський"], 0),

    ("Що враховують під час аналізу ділянки?",
     ["Тільки колір", "Клімат і рельєф", "Лише двері"], 1),

    ("Який об'єкт є прикладом органічної архітектури?",
     ["Будинок над водоспадом", "Колізей", "Парфенон"], 0),

    ("Що створює ритм фасаду?",
     ["Повторення елементів", "Випадкові кольори", "Відсутність вікон"], 0),

    ("Що таке масштаб?",
     ["Співвідношення розмірів", "Колір", "Матеріал"], 0),

    ("Де використано зовнішні інженерні комунікації?",
     ["Центр Помпіду", "Парфенон", "Тадж-Махал"], 0),

    ("Яка мета сталого проєктування?",
     ["Збільшення витрат", "Зменшення впливу на довкілля", "Відмова від світла"], 1)
]


def load_data():
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except:
        return {
            "completed": [],
            "projects": [],
            "notes": ""
        }


data = load_data()


def save_data():
    try:
        DATA_FILE.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
    except Exception as error:
        messagebox.showerror("Помилка", str(error))


# =========================
# MAIN APPLICATION
# =========================

class ArchitectApp:

    def __init__(self, root):
        self.root = root
        self.root.title("ARCHITECT — Architecture Academy")
        self.root.geometry("1200x760")
        self.root.minsize(900, 620)
        self.root.configure(bg=BG)

        self.setup_styles()
        self.create_layout()
        self.show_page("Огляд")

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TButton",
            background=PANEL2,
            foreground=WHITE,
            padding=10,
            borderwidth=0
        )

        style.map(
            "TButton",
            background=[("active", "#40536a")]
        )

        style.configure(
            "Gold.TButton",
            background=GOLD,
            foreground="#151a20",
            padding=11
        )

        style.configure(
            "TEntry",
            fieldbackground=PANEL2,
            foreground=WHITE,
            padding=8
        )

        style.configure(
            "Treeview",
            background=PANEL,
            fieldbackground=PANEL,
            foreground=WHITE,
            rowheight=30
        )

        style.configure(
            "Treeview.Heading",
            background=PANEL2,
            foreground=GOLD
        )

    def create_layout(self):

        self.sidebar = tk.Frame(
            self.root,
            bg="#0b121b",
            width=225
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="A /",
            bg="#0b121b",
            fg=GOLD,
            font=("Segoe UI", 30, "bold")
        ).pack(anchor="w", padx=22, pady=(25, 0))

        tk.Label(
            self.sidebar,
            text="ARCHITECT",
            bg="#0b121b",
            fg=WHITE,
            font=("Segoe UI", 16, "bold")
        ).pack(anchor="w", padx=23)

        tk.Label(
            self.sidebar,
            text="ARCHITECTURE ACADEMY",
            bg="#0b121b",
            fg=MUTED,
            font=("Segoe UI", 8)
        ).pack(anchor="w", padx=23, pady=(0, 25))

        self.navigation = {}

        pages = [
            "Огляд",
            "Академія",
            "Стилі",
            "Будівлі",
            "Тест",
            "Конструктор",
            "Мої проєкти",
            "Нотатки"
        ]

        for page in pages:

            button = tk.Button(
                self.sidebar,
                text="   " + page,
                anchor="w",
                command=lambda p=page: self.show_page(p),
                bg="#0b121b",
                fg=MUTED,
                activebackground=PANEL2,
                activeforeground=GOLD,
                relief="flat",
                font=("Segoe UI", 10),
                padx=15,
                pady=12
            )

            button.pack(fill="x", padx=10, pady=2)
            self.navigation[page] = button

        tk.Label(
            self.sidebar,
            text="VERSION 1.0  •  PYTHON",
            bg="#0b121b",
            fg="#657488",
            font=("Segoe UI", 8)
        ).pack(side="bottom", pady=20)

        self.content = tk.Frame(self.root, bg=BG)
        self.content.pack(
            side="left",
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

    def clear(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def header(self, title, subtitle):
        tk.Label(
            self.content,
            text=title,
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 25, "bold")
        ).pack(anchor="w")

        tk.Label(
            self.content,
            text=subtitle,
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(5, 22))

    def panel(self, parent):
        return tk.Frame(
            parent,
            bg=PANEL,
            padx=20,
            pady=18
        )

    def show_page(self, page):

        self.clear()

        for name, button in self.navigation.items():
            button.configure(
                fg=GOLD if name == page else MUTED,
                bg=PANEL2 if name == page else "#0b121b"
            )

        functions = {
            "Огляд": self.dashboard,
            "Академія": self.academy,
            "Стилі": self.styles_page,
            "Будівлі": self.buildings_page,
            "Тест": self.quiz_page,
            "Конструктор": self.studio_page,
            "Мої проєкти": self.projects_page,
            "Нотатки": self.notes_page
        }

        functions[page]()

    # =========================
    # DASHBOARD
    # =========================

    def dashboard(self):

        self.header(
            "Вітаємо в ARCHITECT",
            "Твій простір для навчання, архітектурних ідей та проєктування."
        )

        hero = self.panel(self.content)
        hero.pack(fill="x", pady=(0, 18))

        tk.Label(
            hero,
            text="THINK  •  DESIGN  •  BUILD",
            bg=PANEL,
            fg=GOLD,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        tk.Label(
            hero,
            text="Архітектура починається з ідеї.",
            bg=PANEL,
            fg=WHITE,
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w", pady=10)

        tk.Label(
            hero,
            text="Вивчай стилі, досліджуй будівлі та створюй власні фасади.",
            bg=PANEL,
            fg=MUTED
        ).pack(anchor="w")

        ttk.Button(
            hero,
            text="Відкрити академію →",
            style="Gold.TButton",
            command=lambda: self.show_page("Академія")
        ).pack(anchor="w", pady=18)

        stats = tk.Frame(self.content, bg=BG)
        stats.pack(fill="x")

        values = [
            (len(LESSONS), "НАВЧАЛЬНИХ УРОКІВ"),
            (len(STYLES), "АРХІТЕКТУРНИХ СТИЛІВ"),
            (len(data["completed"]), "ПРОЙДЕНО УРОКІВ"),
            (len(data["projects"]), "ТВОЇ ПРОЄКТИ")
        ]

        for value, label in values:

            card = self.panel(stats)
            card.pack(side="left", fill="both", expand=True, padx=5)

            tk.Label(
                card,
                text=str(value),
                bg=PANEL,
                fg=GOLD,
                font=("Segoe UI", 25, "bold")
            ).pack(anchor="w")

            tk.Label(
                card,
                text=label,
                bg=PANEL,
                fg=MUTED,
                font=("Segoe UI", 8)
            ).pack(anchor="w")

    # =========================
    # ACADEMY
    # =========================

    def academy(self):

        self.header(
            "Академія",
            "Навчайся архітектурі за структурованими уроками."
        )

        left = tk.Frame(self.content, bg=BG, width=290)
        left.pack(side="left", fill="y", padx=(0, 15))
        left.pack_propagate(False)

        right = self.panel(self.content)
        right.pack(side="left", fill="both", expand=True)

        tk.Label(
            left,
            text="ПРОГРАМА НАВЧАННЯ",
            bg=BG,
            fg=GOLD,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 10))

        title = tk.Label(
            right,
            text="Оберіть навчальний модуль",
            bg=PANEL,
            fg=WHITE,
            font=("Segoe UI", 19, "bold")
        )
        title.pack(anchor="w", pady=10)

        text = tk.Label(
            right,
            text="Оберіть урок зі списку ліворуч.",
            bg=PANEL,
            fg=MUTED,
            justify="left",
            anchor="nw",
            wraplength=600,
            font=("Segoe UI", 11)
        )
        text.pack(fill="both", expand=True)

        status = tk.Label(
            right,
            text="",
            bg=PANEL,
            fg="#78b99a"
        )
        status.pack(anchor="w", pady=10)

        def select_lesson(index):

            name, content = LESSONS[index]

            title.configure(text=name)
            text.configure(text=content)

            if index in data["completed"]:
                status.configure(text="✓ Урок завершено")
            else:
                status.configure(text="Урок ще не завершений")

            for widget in right.winfo_children():
                if getattr(widget, "complete_button", False):
                    widget.destroy()

            button = ttk.Button(
                right,
                text="Позначити як пройдений",
                style="Gold.TButton",
                command=lambda: complete(index)
            )

            button.complete_button = True
            button.pack(anchor="w", pady=5)

        def complete(index):

            if index not in data["completed"]:
                data["completed"].append(index)

            save_data()
            status.configure(text="✓ Урок успішно завершено")

        for i, (name, content) in enumerate(LESSONS):

            ttk.Button(
                left,
                text=f"{i+1:02d}  ·  {name}",
                command=lambda n=i: select_lesson(n)
            ).pack(fill="x", pady=4)

        select_lesson(0)

    # =========================
    # ARCHITECTURE STYLES
    # =========================

    def styles_page(self):

        self.header(
            "Архітектурні стилі",
            "Вивчай історію та характерні особливості архітектури."
        )

        search = tk.StringVar()

        ttk.Entry(
            self.content,
            textvariable=search
        ).pack(fill="x", pady=(0, 12))

        left = tk.Frame(self.content, bg=BG)
        left.pack(side="left", fill="y", padx=(0, 15))

        right = self.panel(self.content)
        right.pack(side="left", fill="both", expand=True)

        listing = tk.Listbox(
            left,
            bg=PANEL,
            fg=WHITE,
            selectbackground="#40536a",
            relief="flat",
            font=("Segoe UI", 11),
            width=27,
            height=20
        )
        listing.pack(fill="y")

        title = tk.Label(
            right,
            text="ОБЕРИ СТИЛЬ",
            bg=PANEL,
            fg=GOLD,
            font=("Segoe UI", 14, "bold")
        )
        title.pack(anchor="w")

        description = tk.Label(
            right,
            text="Інформація про стиль з'явиться тут.",
            bg=PANEL,
            fg=WHITE,
            wraplength=550,
            justify="left",
            font=("Segoe UI", 13)
        )
        description.pack(anchor="w", pady=20)

        filtered = []

        def refresh(*args):

            nonlocal filtered

            query = search.get().lower()

            filtered = [
                style for style in STYLES
                if query in style[0].lower()
                or query in style[1].lower()
            ]

            listing.delete(0, "end")

            for style in filtered:
                listing.insert("end", style[0])

            if filtered:
                listing.selection_set(0)
                show_style()

        def show_style(event=None):

            selected = listing.curselection()

            if not selected:
                return

            style = filtered[selected[0]]

            title.configure(text=style[0].upper())
            description.configure(text=style[1])

        listing.bind("<<ListboxSelect>>", show_style)
        search.trace_add("write", refresh)

        refresh()

    # =========================
    # BUILDING LIBRARY
    # =========================

    def buildings_page(self):

        self.header(
            "Бібліотека будівель",
            "Досліджуй відомі архітектурні споруди світу."
        )

        tree = ttk.Treeview(
            self.content,
            columns=("name", "place", "style"),
            show="headings",
            height=13
        )

        tree.heading("name", text="НАЗВА")
        tree.heading("place", text="РОЗТАШУВАННЯ")
        tree.heading("style", text="НАПРЯМ")

        tree.column("name", width=270)
        tree.column("place", width=220)
        tree.column("style", width=220)

        tree.pack(fill="both", expand=True)

        for i, building in enumerate(BUILDINGS):
            tree.insert(
                "",
                "end",
                iid=str(i),
                values=building[:3]
            )

        info = self.panel(self.content)
        info.pack(fill="x", pady=12)

        label = tk.Label(
            info,
            text="Оберіть будівлю зі списку.",
            bg=PANEL,
            fg=MUTED,
            justify="left"
        )
        label.pack(anchor="w")

        def select(event):

            selected = tree.selection()

            if not selected:
                return

            building = BUILDINGS[int(selected[0])]

            label.configure(
                text=f"{building[0]} · {building[1]}\n\n{building[3]}"
            )

        tree.bind("<<TreeviewSelect>>", select)

    # =========================
    # QUIZ
    # =========================

    def quiz_page(self):

        self.header(
            "Перевір знання",
            "12 запитань про архітектуру."
        )

        self.quiz_index = 0
        self.quiz_score = 0

        self.quiz_panel = self.panel(self.content)
        self.quiz_panel.pack(fill="both", expand=True)

        self.render_question()

    def render_question(self):

        for widget in self.quiz_panel.winfo_children():
            widget.destroy()

        if self.quiz_index >= len(QUESTIONS):

            tk.Label(
                self.quiz_panel,
                text="ТЕСТ ЗАВЕРШЕНО",
                bg=PANEL,
                fg=GOLD,
                font=("Segoe UI", 14, "bold")
            ).pack(anchor="w")

            tk.Label(
                self.quiz_panel,
                text=f"{self.quiz_score} / {len(QUESTIONS)}",
                bg=PANEL,
                fg=WHITE,
                font=("Segoe UI", 38, "bold")
            ).pack(anchor="w", pady=20)

            tk.Label(
                self.quiz_panel,
                text="Чудовий результат!" if self.quiz_score >= 9
                else "Продовжуй навчання!",
                bg=PANEL,
                fg=MUTED
            ).pack(anchor="w")

            ttk.Button(
                self.quiz_panel,
                text="Пройти ще раз",
                style="Gold.TButton",
                command=self.quiz_page
            ).pack(anchor="w", pady=25)

            return

        question, options, correct = QUESTIONS[self.quiz_index]

        tk.Label(
            self.quiz_panel,
            text=f"ПИТАННЯ {self.quiz_index+1} / {len(QUESTIONS)}",
            bg=PANEL,
            fg=GOLD
        ).pack(anchor="w")

        tk.Label(
            self.quiz_panel,
            text=question,
            bg=PANEL,
            fg=WHITE,
            font=("Segoe UI", 18, "bold"),
            wraplength=700
        ).pack(anchor="w", pady=25)

        self.answer = tk.IntVar(value=-1)

        for i, option in enumerate(options):

            tk.Radiobutton(
                self.quiz_panel,
                text=option,
                variable=self.answer,
                value=i,
                bg=PANEL,
                fg=WHITE,
                selectcolor=PANEL2,
                activebackground=PANEL,
                font=("Segoe UI", 11),
                anchor="w"
            ).pack(fill="x", pady=8)

        def next_question():

            answer = self.answer.get()

            if answer == -1:
                messagebox.showinfo(
                    "Відповідь",
                    "Спочатку обери варіант відповіді."
                )
                return

            if answer == correct:
                self.quiz_score += 1

            self.quiz_index += 1
            self.render_question()

        ttk.Button(
            self.quiz_panel,
            text="Наступне питання →",
            style="Gold.TButton",
            command=next_question
        ).pack(anchor="w", pady=25)

    # =========================
    # FACADE DESIGNER
    # =========================

    def studio_page(self):

        self.header(
            "Конструктор фасаду",
            "Створюй власні концепції будівель."
        )

        controls = tk.Frame(self.content, bg=BG)
        controls.pack(fill="x", pady=(0, 15))

        self.floors = tk.IntVar(value=3)
        self.windows = tk.IntVar(value=3)

        self.wall_color = "#c8b99e"
        self.window_color = "#405c72"

        ttk.Label(controls, text="Поверхи").pack(side="left")

        ttk.Spinbox(
            controls,
            from_=1,
            to=8,
            width=4,
            textvariable=self.floors
        ).pack(side="left", padx=8)

        ttk.Label(controls, text="Вікон").pack(side="left")

        ttk.Spinbox(
            controls,
            from_=1,
            to=8,
            width=4,
            textvariable=self.windows
        ).pack(side="left", padx=8)

        ttk.Button(
            controls,
            text="Колір фасаду",
            command=self.choose_wall
        ).pack(side="left", padx=5)

        ttk.Button(
            controls,
            text="Колір вікон",
            command=self.choose_window
        ).pack(side="left", padx=5)

        ttk.Button(
            controls,
            text="Оновити",
            style="Gold.TButton",
            command=self.draw_facade
        ).pack(side="left", padx=5)

        self.canvas = tk.Canvas(
            self.content,
            bg="#dce4e8",
            height=420,
            highlightthickness=0
        )

        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind(
            "<Configure>",
            lambda event: self.draw_facade()
        )

        ttk.Button(
            self.content,
            text="Експорт фасаду",
            command=self.export_facade
        ).pack(anchor="e", pady=12)

        self.draw_facade()

    def choose_wall(self):

        color = colorchooser.askcolor(
            self.wall_color,
            title="Колір фасаду"
        )[1]

        if color:
            self.wall_color = color
            self.draw_facade()

    def choose_window(self):

        color = colorchooser.askcolor(
            self.window_color,
            title="Колір вікон"
        )[1]

        if color:
            self.window_color = color
            self.draw_facade()

    def draw_facade(self):

        if not hasattr(self, "canvas"):
            return

        canvas = self.canvas
        canvas.delete("all")

        width = max(canvas.winfo_width(), 500)
        height = max(canvas.winfo_height(), 350)

        canvas.create_rectangle(
            0, height-50, width, height,
            fill="#b8c5b9",
            outline=""
        )

        building_width = min(470, width * 0.65)
        building_height = min(330, height - 75)

        x = (width-building_width)/2
        y = height-50-building_height

        canvas.create_rectangle(
            x, y,
            x+building_width,
            y+building_height,
            fill=self.wall_color,
            outline="#555555",
            width=2
        )

        floors = max(1, min(8, self.floors.get()))
        windows = max(1, min(8, self.windows.get()))

        floor_height = building_height/floors

        for floor in range(floors):

            top = y + floor*floor_height

            if floor > 0:
                canvas.create_line(
                    x, top,
                    x+building_width, top,
                    fill="#887d70",
                    width=2
                )

            for j in range(windows):

                window_width = min(
                    42,
                    building_width/(windows+1)*0.55
                )

                window_height = min(
                    45,
                    floor_height*0.55
                )

                wx = (
                    x+(j+1)*building_width/(windows+1)
                    - window_width/2
                )

                wy = top+(floor_height-window_height)/2

                canvas.create_rectangle(
                    wx, wy,
                    wx+window_width,
                    wy+window_height,
                    fill=self.window_color,
                    outline="#263b4a",
                    width=2
                )

                canvas.create_line(
                    wx+window_width/2,
                    wy,
                    wx+window_width/2,
                    wy+window_height,
                    fill="#c5d4df"
                )

        door_width = 48
        door_height = min(75, floor_height*0.8)

        canvas.create_rectangle(
            width/2-door_width/2,
            y+building_height-door_height,
            width/2+door_width/2,
            y+building_height,
            fill="#604b3d",
            outline="#3d3029"
        )

        canvas.create_text(
            width/2,
            25,
            text="FACADE STUDY / CONCEPT 01",
            fill="#46535d",
            font=("Segoe UI", 11, "bold")
        )

    def export_facade(self):

        from tkinter import filedialog

        path = filedialog.asksaveasfilename(
            defaultextension=".ps",
            filetypes=[("PostScript", "*.ps")],
            initialfile="architect_facade.ps"
        )

        if path:
            self.canvas.postscript(
                file=path,
                colormode="color"
            )

            messagebox.showinfo(
                "Збережено",
                "Фасад експортовано у форматі PS."
            )

    # =========================
    # PROJECTS
    # =========================

    def projects_page(self):

        self.header(
            "Мої проєкти",
            "Створюй та зберігай власні архітектурні ідеї."
        )

        form = self.panel(self.content)
        form.pack(fill="x", pady=(0, 15))

        tk.Label(
            form,
            text="НОВИЙ ПРОЄКТ",
            bg=PANEL,
            fg=GOLD,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        name = ttk.Entry(form)
        name.pack(fill="x", pady=8)
        name.insert(0, "Назва проєкту")

        description = tk.Text(
            form,
            height=3,
            bg=PANEL2,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        description.pack(fill="x", pady=8)

        listing = tk.Frame(self.content, bg=BG)
        listing.pack(fill="both", expand=True)

        def refresh():

            for widget in listing.winfo_children():
                widget.destroy()

            if not data["projects"]:
                tk.Label(
                    listing,
                    text="Поки що проєктів немає.",
                    bg=BG,
                    fg=MUTED
                ).pack(anchor="w")

            for index, project in enumerate(data["projects"]):

                card = self.panel(listing)
                card.pack(fill="x", pady=5)

                tk.Label(
                    card,
                    text=project["name"],
                    bg=PANEL,
                    fg=GOLD,
                    font=("Segoe UI", 13, "bold")
                ).pack(anchor="w")

                tk.Label(
                    card,
                    text=project["description"],
                    bg=PANEL,
                    fg=WHITE,
                    wraplength=750,
                    justify="left"
                ).pack(anchor="w", pady=6)

                ttk.Button(
                    card,
                    text="Видалити",
                    command=lambda i=index: delete_project(i)
                ).pack(anchor="e")

        def add_project():

            project_name = name.get().strip()
            project_description = description.get(
                "1.0", "end"
            ).strip()

            if not project_name or project_name == "Назва проєкту":
                messagebox.showinfo(
                    "Проєкт",
                    "Введи назву проєкту."
                )
                return

            data["projects"].append({
                "name": project_name,
                "description": project_description
            })

            save_data()

            name.delete(0, "end")
            description.delete("1.0", "end")

            refresh()

        def delete_project(index):

            if messagebox.askyesno(
                "Видалення",
                "Видалити цей проєкт?"
            ):
                data["projects"].pop(index)
                save_data()
                refresh()

        ttk.Button(
            form,
            text="Додати проєкт",
            style="Gold.TButton",
            command=add_project
        ).pack(anchor="e")

        refresh()

    # =========================
    # NOTES
    # =========================

    def notes_page(self):

        self.header(
            "Нотатки",
            "Зберігай власні думки, ідеї та архітектурні спостереження."
        )

        tk.Label(
            self.content,
            text="МОЇ АРХІТЕКТУРНІ НОТАТКИ",
            bg=BG,
            fg=GOLD,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        editor = tk.Text(
            self.content,
            bg=PANEL,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            padx=18,
            pady=15,
            wrap="word",
            font=("Segoe UI", 11)
        )

        editor.pack(fill="both", expand=True, pady=12)
        editor.insert("1.0", data.get("notes", ""))

        def save_notes():

            data["notes"] = editor.get("1.0", "end-1c")
            save_data()

            messagebox.showinfo(
                "Збережено",
                "Нотатки успішно збережені."
            )

        ttk.Button(
            self.content,
            text="Зберегти нотатки",
            style="Gold.TButton",
            command=save_notes
        ).pack(anchor="e")


# =========================
# START
# =========================

if __name__ == "__main__":

    root = tk.Tk()

    app = ArchitectApp(root)

    root.mainloop()
