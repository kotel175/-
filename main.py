import tkinter as tk
from tkinter import ttk, messagebox

from validator import validate_year, validate_rating
from storage import load_data, save_data

GENRES = ["Боевик", "Комедия", "Драма", "Триллер", "Ужасы", "Фантастика",
          "Мультфильм", "Документальный", "Мелодрама", "Другое"]


def on_add():
    """Обработчик кнопки «Добавить фильм»: валидирует и сохраняет запись."""
    title = title_entry.get().strip()
    genre = genre_combo.get().strip()
    year = year_entry.get().strip()
    rating = rating_entry.get().strip()

    if not title:
        messagebox.showerror("Ошибка", "Введите название фильма.")
        return
    if not genre:
        messagebox.showerror("Ошибка", "Выберите жанр.")
        return
    if not year:
        messagebox.showerror("Ошибка", "Введите год выпуска.")
        return
    if not validate_year(year):
        messagebox.showerror("Ошибка", "Год должен быть числом от 1888 до 2100.")
        return
    if not rating:
        messagebox.showerror("Ошибка", "Введите рейтинг фильма.")
        return
    if not validate_rating(rating):
        messagebox.showerror("Ошибка", "Рейтинг должен быть числом от 0 до 10.")
        return

    record = {
        "title": title,
        "genre": genre,
        "year": int(year),
        "rating": float(rating.replace(",", ".")),
    }
    all_records.append(record)
    save_data(all_records)
    title_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
    rating_entry.delete(0, tk.END)
    apply_filter()


def apply_filter():
    """Применяет фильтр по жанру и году выпуска, обновляет таблицу."""
    genre_filter = filter_genre_combo.get()
    year_filter = filter_year_entry.get().strip()

    filtered = all_records[:]
    if genre_filter and genre_filter != "Все":
        filtered = [r for r in filtered if r["genre"] == genre_filter]
    if year_filter:
        try:
            year_val = int(year_filter)
            filtered = [r for r in filtered if r["year"] == year_val]
        except ValueError:
            messagebox.showerror("Ошибка", "Год в фильтре должен быть числом.")
            return

    refresh_table(filtered)


def clear_filter():
    """Сбрасывает фильтры и показывает все записи."""
    filter_genre_combo.set("Все")
    filter_year_entry.delete(0, tk.END)
    refresh_table(all_records)


def refresh_table(records):
    """Перерисовывает таблицу фильмов."""
    for row in tree.get_children():
        tree.delete(row)
    for rec in records:
        tree.insert(
            "", tk.END,
            values=(rec["title"], rec["genre"], rec["year"], f'{rec["rating"]:.1f}'),
        )


# ── Главное окно ──────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Movie Library — Личная кинотека")
root.geometry("720x600")
root.resizable(False, False)

# ── Форма добавления ──────────────────────────────────────────────────────────
form = tk.LabelFrame(root, text="Добавить фильм", padx=10, pady=8)
form.pack(fill=tk.X, padx=12, pady=8)

tk.Label(form, text="Название:").grid(row=0, column=0, sticky=tk.W, pady=3)
title_entry = tk.Entry(form, width=34)
title_entry.grid(row=0, column=1, sticky=tk.W, padx=6)

tk.Label(form, text="Жанр:").grid(row=1, column=0, sticky=tk.W, pady=3)
genre_combo = ttk.Combobox(form, values=GENRES, state="readonly", width=32)
genre_combo.grid(row=1, column=1, sticky=tk.W, padx=6)

tk.Label(form, text="Год выпуска:").grid(row=2, column=0, sticky=tk.W, pady=3)
year_entry = tk.Entry(form, width=14)
year_entry.grid(row=2, column=1, sticky=tk.W, padx=6)

tk.Label(form, text="Рейтинг (0–10):").grid(row=3, column=0, sticky=tk.W, pady=3)
rating_entry = tk.Entry(form, width=14)
rating_entry.grid(row=3, column=1, sticky=tk.W, padx=6)

tk.Button(
    form, text="🎬  Добавить фильм", command=on_add,
    bg="#E53935", fg="white", padx=12, pady=4,
).grid(row=4, column=0, columnspan=2, pady=8)

# ── Фильтр ────────────────────────────────────────────────────────────────────
flt = tk.LabelFrame(root, text="Фильтрация", padx=10, pady=6)
flt.pack(fill=tk.X, padx=12, pady=4)

tk.Label(flt, text="Жанр:").grid(row=0, column=0, sticky=tk.W)
filter_genre_combo = ttk.Combobox(flt, values=["Все"] + GENRES, state="readonly", width=16)
filter_genre_combo.set("Все")
filter_genre_combo.grid(row=0, column=1, padx=6)

tk.Label(flt, text="Год выпуска:").grid(row=0, column=2, sticky=tk.W, padx=(12, 0))
filter_year_entry = tk.Entry(flt, width=10)
filter_year_entry.grid(row=0, column=3, padx=6)

tk.Button(flt, text="Применить", command=apply_filter, padx=8).grid(row=0, column=4, padx=4)
tk.Button(flt, text="Сбросить", command=clear_filter, padx=8).grid(row=0, column=5, padx=4)

# ── Таблица ───────────────────────────────────────────────────────────────────
tbl_frm = tk.LabelFrame(root, text="Список фильмов", padx=8, pady=6)
tbl_frm.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)

columns = ("Название", "Жанр", "Год", "Рейтинг")
tree = ttk.Treeview(tbl_frm, columns=columns, show="headings", height=13)
for col, w in zip(columns, [280, 160, 80, 80]):
    tree.heading(col, text=col)
    tree.column(col, width=w, anchor=tk.CENTER)

sb = ttk.Scrollbar(tbl_frm, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscrollcommand=sb.set)
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
sb.pack(side=tk.RIGHT, fill=tk.Y)

# ── Загрузка данных ───────────────────────────────────────────────────────────
all_records = load_data()
refresh_table(all_records)

root.mainloop()
