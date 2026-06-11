#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Пример программы для Lastlofty Constructor
Простой текстовый редактор
"""

import tkinter as tk
from tkinter import messagebox, filedialog
import os

class SimpleEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Editor - Пример программы")
        self.root.geometry("800x600")
        self.root.configure(bg="#1a1a1a")
        
        self.current_file = None
        
        # Меню
        menubar = tk.Menu(self.root, bg="#1a1a1a", fg="white")
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0, bg="#1a1a1a", fg="white")
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Новый", command=self.new_file)
        file_menu.add_command(label="Открыть...", command=self.open_file)
        file_menu.add_command(label="Сохранить", command=self.save_file)
        file_menu.add_command(label="Сохранить как...", command=self.save_as)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.destroy)
        
        # Текстовое поле
        self.text_area = tk.Text(self.root, wrap="word", 
                                bg="#0a0a0a", fg="white",
                                insertbackground="white",
                                font=("Consolas", 12),
                                padx=10, pady=10)
        self.text_area.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Статусная строка
        self.status = tk.Label(self.root, text="Готов", 
                              bg="#1a1a1a", fg="#888888",
                              font=("Consolas", 10))
        self.status.pack(fill="x", padx=10, pady=5)
    
    def new_file(self):
        self.text_area.delete(1.0, "end")
        self.current_file = None
        self.status.config(text="Новый файл")
    
    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")])
        if path:
            with open(path, 'r', encoding='utf-8') as f:
                self.text_area.delete(1.0, "end")
                self.text_area.insert(1.0, f.read())
            self.current_file = path
            self.status.config(text=f"Открыт: {os.path.basename(path)}")
    
    def save_file(self):
        if self.current_file:
            with open(self.current_file, 'w', encoding='utf-8') as f:
                f.write(self.text_area.get(1.0, "end"))
            self.status.config(text=f"Сохранен: {os.path.basename(self.current_file)}")
        else:
            self.save_as()
    
    def save_as(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt",
                                           filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")])
        if path:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(self.text_area.get(1.0, "end"))
            self.current_file = path
            self.status.config(text=f"Сохранен: {os.path.basename(path)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleEditor(root)
    root.mainloop()
