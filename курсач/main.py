import tkinter as tk
from tkinter import messagebox

# ---------- Цвета ----------
BG = "#F7F9FC"
CARD = "#FFFFFF"
PRIMARY = "#4CAF50"
PRIMARY_DARK = "#388E3C"
TEXT = "#1F2937"
MUTED = "#6B7280"
BORDER = "#E5E7EB"
ERROR_BG = "#FDECEA"
ERROR_BORDER = "#D32F2F"
ERROR_TEXT = "#B71C1C"

# ---------- Демо-данные ----------
RECIPES = [
    {
        "id": 1,
        "title": "Омлет с помидорами и зеленью",
        "time": "15 мин",
        "complexity": "Простой",
        "kcal": "210 ккал / порция",
        "products": ["яйца", "помидоры", "зелень", "молоко", "соль"],
        "steps": [
            "Взбейте 3 яйца с 30 мл молока и щепоткой соли.",
            "Нарежьте помидор кубиками, зелень мелко порубите.",
            "Разогрейте сковороду, вылейте яичную смесь.",
            "Добавьте помидоры и зелень, готовьте 3–4 минуты.",
            "Сложите омлет пополам и подавайте горячим.",
        ],
        "rating": 4.8,
    },
    {
        "id": 2,
        "title": "Паста с курицей и сливками",
        "time": "25 мин",
        "complexity": "Средний",
        "kcal": "480 ккал / порция",
        "products": ["паста", "курица", "сливки", "чеснок", "пармезан"],
        "steps": [
            "Отварите пасту согласно инструкции на упаковке.",
            "Обжарьте курицу кусочками до золотистой корочки.",
            "Добавьте чеснок и сливки, тушите 5 минут.",
            "Смешайте с пастой и посыпьте пармезаном.",
        ],
        "rating": 4.6,
    },
    {
        "id": 3,
        "title": "Салат с тунцом и яйцом",
        "time": "10 мин",
        "complexity": "Простой",
        "kcal": "180 ккал / порция",
        "products": ["тунец", "яйца", "салат", "помидоры", "оливковое масло"],
        "steps": [
            "Отварите яйца вкрутую и нарежьте кубиками.",
            "Порвите салат, нарежьте помидоры.",
            "Смешайте с тунцом и заправьте маслом.",
            "Посолите, поперчите и подавайте.",
        ],
        "rating": 4.5,
    },
]

RECOGNIZED_PRODUCTS = ["яйца", "помидоры", "зелень", "молоко", "паста", "курица"]


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ИИ-помощник в готовке")
        self.geometry("960x640")
        self.configure(bg=BG)
        self.current_user = None
        self.favorites = set()
        self.screen = None
        self.show_login()

    def clear(self):
        if self.screen is not None:
            self.screen.destroy()
        self.screen = tk.Frame(self, bg=BG)
        self.screen.pack(fill="both", expand=True)

    # ---------- Авторизация ----------
    def show_login(self):
        self.clear()
        f = self.screen
        wrap = tk.Frame(f, bg=BG)
        wrap.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(wrap, text="ИИ-помощник в готовке", font=("Arial", 22, "bold"),
                 bg=BG, fg=TEXT).pack(pady=(0, 4))
        tk.Label(wrap, text="Войдите в учётную запись", font=("Arial", 11),
                 bg=BG, fg=MUTED).pack(pady=(0, 20))

        card = tk.Frame(wrap, bg=CARD, highlightbackground=BORDER, highlightthickness=1,
                        padx=28, pady=24)
        card.pack()

        tk.Label(card, text="Логин", bg=CARD, fg=TEXT).grid(row=0, column=0, sticky="w", pady=4)
        self.e_login = tk.Entry(card, width=32, relief="solid", bd=1)
        self.e_login.grid(row=1, column=0, pady=(0, 10))

        tk.Label(card, text="Пароль", bg=CARD, fg=TEXT).grid(row=2, column=0, sticky="w", pady=4)
        self.e_pass = tk.Entry(card, width=32, show="*", relief="solid", bd=1)
        self.e_pass.grid(row=3, column=0, pady=(0, 14))

        tk.Button(card, text="Войти", bg=PRIMARY, fg="white", relief="flat",
                  width=28, command=self.do_login).grid(row=4, column=0, pady=4)
        tk.Button(card, text="Зарегистрироваться", bg="#E5E7EB", fg=TEXT,
                  relief="flat", width=28,
                  command=lambda: messagebox.showinfo("Регистрация", "Заглушка")).grid(row=5, column=0, pady=4)
        tk.Button(card, text="Продолжить как гость", bg="#E5E7EB", fg=TEXT,
                  relief="flat", width=28,
                  command=lambda: self.open_main("Гость")).grid(row=6, column=0, pady=4)

        tk.Label(wrap, text="Демо-доступ: user / 1234", font=("Arial", 9),
                 bg=BG, fg=MUTED).pack(pady=(12, 0))

    def do_login(self):
        login = self.e_login.get().strip()
        pwd = self.e_pass.get().strip()
        if not login or not pwd:
            messagebox.showwarning("Вход", "Введите логин и пароль.")
            return
        if login == "user" and pwd == "1234":
            self.open_main("Иван")
        else:
            messagebox.showerror("Вход", "Неверный логин или пароль.")

    # ---------- Главный экран ----------
    def open_main(self, username):
        self.current_user = username
        self.clear()
        f = self.screen

        top = tk.Frame(f, bg=CARD, height=56, highlightbackground=BORDER, highlightthickness=1)
        top.pack(fill="x")
        top.pack_propagate(False)
        tk.Label(top, text="🍳 ИИ-помощник в готовке", font=("Arial", 14, "bold"),
                 bg=CARD, fg=TEXT).pack(side="left", padx=20)
        tk.Label(top, text=f"Пользователь: {username}", bg=CARD, fg=MUTED).pack(side="right", padx=(0, 10))
        tk.Button(top, text="Выйти", bg="#E5E7EB", fg=TEXT, relief="flat",
                  command=self.show_login).pack(side="right", padx=10)

        left = tk.Frame(f, bg=CARD, width=200, highlightbackground=BORDER, highlightthickness=1)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)

        menu_items = [
            ("🏠 Главная", self.open_main_home),
            ("📷 Распознать продукты", self.open_scan),
            ("⭐ Избранное", self.open_favorites),
            ("👤 Профиль", lambda: messagebox.showinfo("Профиль", "Заглушка")),
        ]
        for label, cmd in menu_items:
            tk.Button(left, text=label, bg=CARD, fg=TEXT, relief="flat",
                      anchor="w", padx=14, pady=10, command=cmd).pack(fill="x")

        right = tk.Frame(f, bg=BG)
        right.pack(side="left", fill="both", expand=True, padx=20, pady=20)
        self.render_home(right)

    def open_main_home(self):
        self.open_main(self.current_user)

    def render_home(self, right):
        tk.Label(right, text="Что приготовить сегодня?", font=("Arial", 18, "bold"),
                 bg=BG, fg=TEXT).pack(anchor="w")

        upload = tk.Frame(right, bg=CARD, highlightbackground=BORDER,
                          highlightthickness=2, height=110)
        upload.pack(fill="x", pady=14)
        upload.pack_propagate(False)
        tk.Label(upload, text="📷  Загрузить фото продуктов",
                 font=("Arial", 13, "bold"), bg=CARD, fg=PRIMARY).pack(pady=(20, 4))
        tk.Label(upload, text="Сфотографируйте продукты или выберите изображение",
                 bg=CARD, fg=MUTED).pack()

        tk.Label(right, text="Распознанные продукты:", font=("Arial", 11, "bold"),
                 bg=BG, fg=TEXT).pack(anchor="w", pady=(6, 4))
        chips = tk.Frame(right, bg=BG)
        chips.pack(anchor="w", pady=(0, 10))
        for p in RECOGNIZED_PRODUCTS:
            tk.Label(chips, text=p, bg="#E8F5E9", fg=PRIMARY_DARK,
                     padx=10, pady=4).pack(side="left", padx=4)

        tk.Label(right, text="Подходящие рецепты:", font=("Arial", 11, "bold"),
                 bg=BG, fg=TEXT).pack(anchor="w", pady=(10, 6))

        list_wrap = tk.Frame(right, bg=BG)
        list_wrap.pack(fill="both", expand=True)
        for r in RECIPES:
            self.render_recipe_card(list_wrap, r)

    def render_recipe_card(self, parent, r):
        card = tk.Frame(parent, bg=CARD, highlightbackground=BORDER, highlightthickness=1,
                        padx=14, pady=10)
        card.pack(fill="x", pady=6)

        tk.Label(card, text=r["title"], font=("Arial", 13, "bold"),
                 bg=CARD, fg=TEXT).pack(anchor="w")
        tk.Label(card, text=f"⏱ {r['time']}   •   Сложность: {r['complexity']}   •   {r['kcal']}",
                 bg=CARD, fg=MUTED).pack(anchor="w", pady=(2, 6))

        btns = tk.Frame(card, bg=CARD)
        btns.pack(fill="x")
        tk.Button(btns, text="Открыть рецепт", bg=PRIMARY, fg="white",
                  relief="flat", padx=14,
                  command=lambda rec=r: self.open_recipe(rec)).pack(side="left")
        fav_text = "★ В избранном" if r["id"] in self.favorites else "☆ В избранное"
        tk.Button(btns, text=fav_text, bg="#E5E7EB", fg=TEXT, relief="flat", padx=14,
                  command=lambda rec=r, b=btns: self.toggle_fav(rec, b)).pack(side="left", padx=8)

    def toggle_fav(self, r, btns):
        if r["id"] in self.favorites:
            self.favorites.remove(r["id"])
            btns.winfo_children()[1].config(text="☆ В избранное")
        else:
            self.favorites.add(r["id"])
            btns.winfo_children()[1].config(text="★ В избранном")

    # ---------- Распознавание ----------
    def open_scan(self):
        self.clear()
        f = self.screen

        top = tk.Frame(f, bg=CARD, height=56, highlightbackground=BORDER, highlightthickness=1)
        top.pack(fill="x")
        top.pack_propagate(False)
        tk.Label(top, text="📷  Распознавание продуктов", font=("Arial", 14, "bold"),
                 bg=CARD, fg=TEXT).pack(side="left", padx=20)
        tk.Button(top, text="Назад", bg="#E5E7EB", fg=TEXT, relief="flat",
                  command=lambda: self.open_main(self.current_user)).pack(side="right", padx=10)

        body = tk.Frame(f, bg=BG)
        body.pack(fill="both", expand=True, padx=30, pady=30)

        area = tk.Frame(body, bg=CARD, highlightbackground=BORDER, highlightthickness=2,
                        height=260)
        area.pack(fill="x")
        area.pack_propagate(False)
        tk.Label(area, text="📸", font=("Arial", 60), bg=CARD, fg=MUTED).pack(pady=(40, 6))
        tk.Label(area, text="Нажмите, чтобы сделать фото или загрузить изображение",
                 bg=CARD, fg=MUTED).pack()

        tk.Button(body, text="Распознать", bg=PRIMARY, fg="white", relief="flat",
                  width=30, pady=6,
                  command=self.show_error_dialog).pack(pady=20)

        tk.Label(body, text="После распознавания система предложит список блюд "
                            "с учётом ваших предпочтений.",
                 bg=BG, fg=MUTED).pack()

    def show_error_dialog(self):
        dialog = tk.Toplevel(self)
        dialog.title("Ошибка распознавания")
        dialog.geometry("480x260")
        dialog.configure(bg=CARD)
        dialog.resizable(False, False)
        dialog.transient(self)
        dialog.grab_set()

        self.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() - 480) // 2
        y = self.winfo_rooty() + (self.winfo_height() - 260) // 2
        dialog.geometry(f"480x260+{x}+{y}")

        header = tk.Frame(dialog, bg=CARD, height=40)
        header.pack(fill="x", padx=16, pady=(12, 0))
        header.pack_propagate(False)

        tk.Label(header, text="Сообщение об ошибке", font=("Arial", 12, "bold"),
                 bg=CARD, fg=TEXT).pack(side="left")
        tk.Button(header, text="✕", bg=CARD, fg=MUTED, relief="flat",
                  font=("Arial", 11, "bold"), command=dialog.destroy).pack(side="right")

        body = tk.Frame(dialog, bg=ERROR_BG, highlightbackground=ERROR_BORDER,
                        highlightthickness=1, padx=18, pady=16)
        body.pack(fill="both", expand=True, padx=16, pady=(8, 12))

        icon_row = tk.Frame(body, bg=ERROR_BG)
        icon_row.pack(fill="x")
        tk.Label(icon_row, text="⚠", font=("Arial", 26),
                 bg=ERROR_BG, fg=ERROR_BORDER).pack(side="left", padx=(0, 12))

        text_col = tk.Frame(icon_row, bg=ERROR_BG)
        text_col.pack(side="left", fill="x", expand=True)
        tk.Label(text_col, text="Не удалось распознать продукты, попробуйте снова",
                 font=("Arial", 11, "bold"), bg=ERROR_BG, fg=ERROR_TEXT,
                 wraplength=340, justify="left").pack(anchor="w")
        tk.Label(text_col,
                 text="Изображение слишком размытое, плохо освещено "
                      "или на нём не обнаружены продукты. "
                      "Сделайте более чёткое фото и повторите попытку.",
                 font=("Arial", 9), bg=ERROR_BG, fg=MUTED,
                 wraplength=340, justify="left").pack(anchor="w", pady=(6, 0))

        buttons = tk.Frame(dialog, bg=CARD)
        buttons.pack(fill="x", padx=16, pady=(0, 14))
        tk.Button(buttons, text="Закрыть", bg="#E5E7EB", fg=TEXT,
                  relief="flat", width=18, pady=6,
                  command=dialog.destroy).pack(side="right", padx=(8, 0))
        tk.Button(buttons, text="Попробовать снова", bg=PRIMARY, fg="white",
                  relief="flat", width=22, pady=6,
                  command=dialog.destroy).pack(side="right")

    # ---------- Рецепт ----------
    def open_recipe(self, r):
        self.clear()
        f = self.screen

        top = tk.Frame(f, bg=CARD, height=56, highlightbackground=BORDER, highlightthickness=1)
        top.pack(fill="x")
        top.pack_propagate(False)
        tk.Label(top, text="Рецепт", font=("Arial", 14, "bold"),
                 bg=CARD, fg=TEXT).pack(side="left", padx=20)
        tk.Button(top, text="Назад", bg="#E5E7EB", fg=TEXT, relief="flat",
                  command=lambda: self.open_main(self.current_user)).pack(side="right", padx=10)

        body = tk.Frame(f, bg=BG)
        body.pack(fill="both", expand=True, padx=30, pady=20)

        tk.Label(body, text=r["title"], font=("Arial", 20, "bold"),
                 bg=BG, fg=TEXT).pack(anchor="w")
        tk.Label(body, text=f"⏱ {r['time']}   •   {r['complexity']}   •   {r['kcal']}   •   ★ {r['rating']}",
                 bg=BG, fg=MUTED).pack(anchor="w", pady=(4, 14))

        tk.Label(body, text="Ингредиенты:", font=("Arial", 13, "bold"),
                 bg=BG, fg=TEXT).pack(anchor="w")
        for p in r["products"]:
            tk.Label(body, text=f"•  {p}", bg=BG, fg=TEXT).pack(anchor="w", padx=10)

        tk.Label(body, text="Пошаговая инструкция:", font=("Arial", 13, "bold"),
                 bg=BG, fg=TEXT).pack(anchor="w", pady=(14, 4))
        for i, s in enumerate(r["steps"], 1):
            tk.Label(body, text=f"{i}. {s}", bg=BG, fg=TEXT, wraplength=820,
                     justify="left").pack(anchor="w", padx=10, pady=2)

        ctrl = tk.Frame(body, bg=BG)
        ctrl.pack(fill="x", pady=20)
        fav_text = "★ В избранном" if r["id"] in self.favorites else "☆ В избранное"
        tk.Button(ctrl, text=fav_text, bg="#E5E7EB", fg=TEXT, relief="flat",
                  padx=14,
                  command=lambda rec=r, c=ctrl: self.fav_from_recipe(rec, c)).pack(side="left")
        tk.Button(ctrl, text="Оценить рецепт", bg=PRIMARY, fg="white", relief="flat",
                  padx=14,
                  command=lambda: messagebox.showinfo("Оценка", "Спасибо! Оценка сохранена.")).pack(side="left", padx=8)

    def fav_from_recipe(self, r, ctrl):
        if r["id"] in self.favorites:
            self.favorites.remove(r["id"])
            ctrl.winfo_children()[0].config(text="☆ В избранное")
        else:
            self.favorites.add(r["id"])
            ctrl.winfo_children()[0].config(text="★ В избранном")

    # ---------- Избранное ----------
    def open_favorites(self):
        self.clear()
        f = self.screen

        top = tk.Frame(f, bg=CARD, height=56, highlightbackground=BORDER, highlightthickness=1)
        top.pack(fill="x")
        top.pack_propagate(False)
        tk.Label(top, text="⭐ Избранные рецепты", font=("Arial", 14, "bold"),
                 bg=CARD, fg=TEXT).pack(side="left", padx=20)
        tk.Button(top, text="Назад", bg="#E5E7EB", fg=TEXT, relief="flat",
                  command=lambda: self.open_main(self.current_user)).pack(side="right", padx=10)

        body = tk.Frame(f, bg=BG)
        body.pack(fill="both", expand=True, padx=20, pady=20)

        favs = [r for r in RECIPES if r["id"] in self.favorites]
        if not favs:
            tk.Label(body, text="Пока нет избранных рецептов.", bg=BG, fg=MUTED).pack(pady=40)
            return

        for r in favs:
            self.render_recipe_card(body, r)


if __name__ == "__main__":
    App().mainloop()