#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Генератор паролей для Lastlofty Constructor
"""

import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip

class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator - Утилита")
        self.root.geometry("500x400")
        self.root.configure(bg="#1a1a1a")
        self.root.resizable(False, False)
        
        # Заголовок
        title = tk.Label(self.root, text="◈ ГЕНЕРАТОР ПАРОЛЕЙ ◈", 
                        font=("Consolas", 20, "bold"),
                        fg="white", bg="#1a1a1a")
        title.pack(pady=20)
        
        # Настройки
        settings_frame = tk.Frame(self.root, bg="#1a1a1a")
        settings_frame.pack(pady=10)
        
        # Длина пароля
        tk.Label(settings_frame, text="Длина пароля:", 
                font=("Consolas", 12),
                fg="white", bg="#1a1a1a").pack(anchor="w")
        
        self.length_var = tk.IntVar(value=16)
        length_scale = tk.Scale(settings_frame, from_=8, to=64, 
                               orient="horizontal", variable=self.length_var,
                               bg="#1a1a1a", fg="white", highlightthickness=0,
                               troughcolor="#333333", activebackground="white",
                               length=300)
        length_scale.pack()
        
        # Опции
        options_frame = tk.Frame(self.root, bg="#1a1a1a")
        options_frame.pack(pady=10)
        
        self.use_upper = tk.BooleanVar(value=True)
        self.use_lower = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_special = tk.BooleanVar(value=True)
        
        tk.Checkbutton(options_frame, text="Заглавные буквы (A-Z)", 
                      variable=self.use_upper,
                      font=("Consolas", 11),
                      fg="white", bg="#1a1a1a", selectcolor="#333333",
                      activebackground="#1a1a1a", activeforeground="white").pack(anchor="w")
        
        tk.Checkbutton(options_frame, text="Строчные буквы (a-z)", 
                      variable=self.use_lower,
                      font=("Consolas", 11),
                      fg="white", bg="#1a1a1a", selectcolor="#333333",
                      activebackground="#1a1a1a", activeforeground="white").pack(anchor="w")
        
        tk.Checkbutton(options_frame, text="Цифры (0-9)", 
                      variable=self.use_digits,
                      font=("Consolas", 11),
                      fg="white", bg="#1a1a1a", selectcolor="#333333",
                      activebackground="#1a1a1a", activeforeground="white").pack(anchor="w")
        
        tk.Checkbutton(options_frame, text="Спецсимволы (!@#$%)", 
                      variable=self.use_special,
                      font=("Consolas", 11),
                      fg="white", bg="#1a1a1a", selectcolor="#333333",
                      activebackground="#1a1a1a", activeforeground="white").pack(anchor="w")
        
        # Результат
        result_frame = tk.Frame(self.root, bg="#1a1a1a")
        result_frame.pack(pady=20)
        
        self.password_var = tk.StringVar(value="")
        result_entry = tk.Entry(result_frame, textvariable=self.password_var,
                               font=("Consolas", 14),
                               bg="#0a0a0a", fg="#33ff33",
                               insertbackground="white",
                               relief="solid", width=35,
                               justify="center")
        result_entry.pack(pady=5)
        
        # Кнопки
        btn_frame = tk.Frame(self.root, bg="#1a1a1a")
        btn_frame.pack(pady=10)
        
        generate_btn = tk.Button(btn_frame, text="🎲 СГЕНЕРИРОВАТЬ", 
                                font=("Consolas", 14, "bold"),
                                bg="white", fg="black",
                                relief="flat", width=18,
                                cursor="hand2", command=self.generate)
        generate_btn.pack(side="left", padx=5)
        
        copy_btn = tk.Button(btn_frame, text="📋 КОПИРОВАТЬ", 
                            font=("Consolas", 14),
                            bg="#333333", fg="white",
                            relief="flat", width=15,
                            cursor="hand2", command=self.copy)
        copy_btn.pack(side="left", padx=5)
    
    def generate(self):
        chars = ""
        if self.use_upper.get():
            chars += string.ascii_uppercase
        if self.use_lower.get():
            chars += string.ascii_lowercase
        if self.use_digits.get():
            chars += string.digits
        if self.use_special.get():
            chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        if not chars:
            messagebox.showwarning("Внимание", "Выберите хотя бы один тип символов")
            return
        
        length = self.length_var.get()
        password = ''.join(random.choice(chars) for _ in range(length))
        self.password_var.set(password)
    
    def copy(self):
        password = self.password_var.get()
        if password:
            try:
                pyperclip.copy(password)
                messagebox.showinfo("Успех", "Пароль скопирован в буфер обмена!")
            except:
                messagebox.showerror("Ошибка", "Не удалось скопировать пароль")
        else:
            messagebox.showwarning("Внимание", "Сначала сгенерируйте пароль")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGenerator(root)
    root.mainloop()
