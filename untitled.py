import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os

# Создаем основной класс приложения
class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Password Generator")
        self.history = []

        # Настройка интерфейса
        self.setup_ui()
        self.load_history()

    def setup_ui(self):
        # Длина пароля
        ttk.Label(self.root, text="Длина пароля:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.length_slider = ttk.Scale(self.root, from_=4, to=32, orient='horizontal', command=self.update_length_label)
        self.length_slider.set(12)
        self.length_slider.grid(row=0, column=1, padx=5, pady=5)

        self.length_label = ttk.Label(self.root, text="12")
        self.length_label.grid(row=0, column=2, padx=5, pady=5)

        # Чекбоксы
        self.include_digits = tk.BooleanVar()
        self.include_letters = tk.BooleanVar()
        self.include_symbols = tk.BooleanVar()

        ttk.Checkbutton(self.root, text="Цифры", variable=self.include_digits).grid(row=1, column=0, sticky='w')
        ttk.Checkbutton(self.root, text="Буквы", variable=self.include_letters).grid(row=1, column=1, sticky='w')
        ttk.Checkbutton(self.root, text="Спецсимволы", variable=self.include_symbols).grid(row=1, column=2, sticky='w')

        # Кнопка генерации
        self.generate_button = ttk.Button(self.root, text="Генерировать", command=self.generate_password)
        self.generate_button.grid(row=2, column=0, columnspan=3, pady=10)

        # Таблица истории
        columns = ('password', 'length', 'characters')
        self.tree = ttk.Treeview(self.root, columns=columns, show='headings')
        self.tree.heading('password', text='Пароль')
        self.tree.heading('length', text='Длина')
        self.tree.heading('characters', text='Использованные символы')
        self.tree.grid(row=3, column=0, columnspan=3, padx=5, pady=5)

    def update_length_label(self, event):
        self.length_label.config(text=str(int(float(self.length_slider.get()))))

    def generate_password(self):
        length = int(self.length_slider.get())
        characters = ""

        if self.include_digits.get():
            characters += "0123456789"
        if self.include_letters.get():
            characters += "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if self.include_symbols.get():
            characters += "!@#$%^&*()-_=+[]{}|;:'\",.<>/?"

        if not characters:
            messagebox.showwarning("Ошибка", "Выберите хотя бы один тип символов!")
            return

        password = ''.join(random.choice(characters) for _ in range(length))

        # Добавляем в историю
        entry = {
            'password': password,
            'length': length,
            'characters': characters
        }
        self.history.append(entry)
        self.save_history()
        self.update_history_table()

    def save_history(self):
        with open("history.json", "w", encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

    def load_history(self):
        if os.path.exists("history.json"):
            with open("history.json", "r", encoding='utf-8') as f:
                self.history = json.load(f)
            self.update_history_table()

    def update_history_table(self):
        # Очистить таблицу
        for item in self.tree.get_children():
            self.tree.delete(item)
        # Заполнить
        for entry in self.history:
            self.tree.insert('', 'end', values=(entry['password'], entry['length'], entry['characters']))

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()