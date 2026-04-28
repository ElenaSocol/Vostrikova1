import tkinter as tk
from tkinter import ttk, messagebox
import json

class BookTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Book Tracker — Моя библиотека")
        self.root.geometry("800x550")
        
        self.books = self.load_data()

        # Панель ввода
        frame_input = tk.LabelFrame(root, text="Добавить новую книгу", padx=10, pady=10)
        frame_input.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_input, text="Название:").grid(row=0, column=0)
        self.entry_title = tk.Entry(frame_input, width=25)
        self.entry_title.grid(row=0, column=1, padx=5)

        tk.Label(frame_input, text="Автор:").grid(row=0, column=2)
        self.entry_author = tk.Entry(frame_input, width=25)
        self.entry_author.grid(row=0, column=3, padx=5)

        tk.Label(frame_input, text="Жанр:").grid(row=1, column=0, pady=5)
        self.combo_genre = ttk.Combobox(frame_input, values=["Фантастика", "Детектив", "Классика", "Научпоп", "Фэнтези"], width=22)
        self.combo_genre.grid(row=1, column=1, padx=5)

        tk.Label(frame_input, text="Страниц:").grid(row=1, column=2)
        self.entry_pages = tk.Entry(frame_input, width=25)
        self.entry_pages.grid(row=1, column=3, padx=5)

        self.btn_add = tk.Button(frame_input, text="Добавить книгу", command=self.add_book, bg="#4CAF50", fg="white")
        self.btn_add.grid(row=2, column=0, columnspan=4, sticky="we", pady=10)

        # Панель фильтров
        frame_filters = tk.LabelFrame(root, text="Фильтрация", padx=10, pady=5)
        frame_filters.pack(fill="x", padx=10)

        tk.Label(frame_filters, text="Жанр:").grid(row=0, column=0)
        self.filter_genre = tk.Entry(frame_filters, width=15)
        self.filter_genre.grid(row=0, column=1, padx=5)

        tk.Label(frame_filters, text="Мин. страниц:").grid(row=0, column=2)
        self.filter_pages = tk.Entry(frame_filters, width=10)
        self.filter_pages.grid(row=0, column=3, padx=5)

        btn_apply = tk.Button(frame_filters, text="Применить", command=self.update_table)
        btn_apply.grid(row=0, column=4, padx=5)

        btn_reset = tk.Button(frame_filters, text="Сброс", command=self.reset_filters)
        btn_reset.grid(row=0, column=5)

        # Таблица Treeview
        columns = ("title", "author", "genre", "pages")
        self.tree = ttk.Treeview(root, columns=columns, show='headings')
        self.tree.heading("title", text="Название")
        self.tree.heading("author", text="Автор")
        self.tree.heading("genre", text="Жанр")
        self.tree.heading("pages", text="Страниц")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.update_table()

    def add_book(self):
        title = self.entry_title.get().strip()
        author = self.entry_author.get().strip()
        genre = self.combo_genre.get().strip()
        pages = self.entry_pages.get().strip()

        # Проверка на пустые поля
        if not all([title, author, genre, pages]):
            messagebox.showerror("Ошибка", "Все поля должны быть заполнены!")
            return

        # Проверка количества страниц
        try:
            pages = int(pages)
            if pages <= 0: raise ValueError
        except ValueError:
            messagebox.showerror("Ошибка", "Количество страниц должно быть целым положительным числом.")
            return

        self.books.append({"title": title, "author": author, "genre": genre, "pages": pages})
        self.save_data()
        self.update_table()
        
        # Очистка полей
        self.entry_title.delete(0, tk.END)
        self.entry_author.delete(0, tk.END)
        self.entry_pages.delete(0, tk.END)

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        f_genre = self.filter_genre.get().lower()
        f_pages = self.filter_pages.get()

        for book in self.books:
            # Фильтр по жанру
            if f_genre and f_genre not in book['genre'].lower():
                continue
            # Фильтр по количеству страниц
            if f_pages:
                try:
                    if book['pages'] < int(f_pages): continue
                except: pass
            
            self.tree.insert("", tk.END, values=(book['title'], book['author'], book['genre'], book['pages']))

    def reset_filters(self):
        self.filter_genre.delete(0, tk.END)
        self.filter_pages.delete(0, tk.END)
        self.update_table()

    def save_data(self):
        with open("library.json", "w", encoding="utf-8") as f:
            json.dump(self.books, f, ensure_ascii=False, indent=4)

    def load_data(self):
        try:
            with open("library.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

if __name__ == "__main__":
    root = tk.Tk()
    app = BookTracker(root)
    root.mainloop()
