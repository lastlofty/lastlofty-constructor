#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Шифратор текста для Lastlofty Constructor
Поддерживает шифр Цезаря и XOR шифрование
"""

import tkinter as tk
from tkinter import messagebox, filedialog
import os

class TextCipher:
    def __init__(self, root):
        self.root = root
        self.root.title("Text Cipher - Шифратор текста")
        self.root.geometry("900x700")
        self.root.configure(bg="#1a1a1a")
        
        # Заголовок
        title = tk.Label(self.root, text="◈ ШИФРАТОР ТЕКСТА ◈", 
                        font=("Consolas", 24, "bold"),
                        fg="white", bg="#1a1a1a")
        title.pack(pady=10)
        
        # Выбор метода шифрования
        method_frame = tk.Frame(self.root, bg="#1a1a1a")
        method_frame.pack(pady=10)
        
        tk.Label(method_frame, text="Метод шифрования:", 
                font=("Consolas", 12),
                fg="white", bg="#1a1a1a").pack(side="left", padx=5)
        
        self.method_var = tk.StringVar(value="caesar")
        tk.Radiobutton(method_frame, text="Шифр Цезаря", 
                      variable=self.method_var, value="caesar",
                      font=("Consolas", 11),
                      fg="white", bg="#1a1a1a", selectcolor="#333333",
                      activebackground="#1a1a1a", activeforeground="white").pack(side="left", padx=10)
        
        tk.Radiobutton(method_frame, text="XOR шифрование", 
                      variable=self.method_var, value="xor",
                      font=("Consolas", 11),
                      fg="white", bg="#1a1a1a", selectcolor="#333333",
                      activebackground="#1a1a1a", activeforeground="white").pack(side="left", padx=10)
        
        # Ключ
        key_frame = tk.Frame(self.root, bg="#1a1a1a")
        key_frame.pack(pady=10)
        
        tk.Label(key_frame, text="Ключ (число для Цезаря / текст для XOR):", 
                font=("Consolas", 12),
                fg="white", bg="#1a1a1a").pack(anchor="w")
        
        self.key_entry = tk.Entry(key_frame, font=("Consolas", 14),
                                 bg="#0a0a0a", fg="white",
                                 insertbackground="white",
                                 relief="solid", width=40)
        self.key_entry.pack(pady=5)
        self.key_entry.insert(0, "3")
        
        # Текстовые поля
        text_frame = tk.Frame(self.root, bg="#1a1a1a")
        text_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Входной текст
        input_frame = tk.Frame(text_frame, bg="#1a1a1a")
        input_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        tk.Label(input_frame, text="ИСХОДНЫЙ ТЕКСТ", 
                font=("Consolas", 12, "bold"),
                fg="#888888", bg="#1a1a1a").pack(anchor="w")
        
        self.input_text = tk.Text(input_frame, wrap="word", 
                                 bg="#0a0a0a", fg="white",
                                 insertbackground="white",
                                 font=("Consolas", 11),
                                 padx=10, pady=10, height=15)
        self.input_text.pack(fill="both", expand=True)
        
        # Выходной текст
        output_frame = tk.Frame(text_frame, bg="#1a1a1a")
        output_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        tk.Label(output_frame, text="РЕЗУЛЬТАТ", 
                font=("Consolas", 12, "bold"),
                fg="#888888", bg="#1a1a1a").pack(anchor="w")
        
        self.output_text = tk.Text(output_frame, wrap="word", 
                                  bg="#0a0a0a", fg="#33ff33",
                                  insertbackground="white",
                                  font=("Consolas", 11),
                                  padx=10, pady=10, height=15)
        self.output_text.pack(fill="both", expand=True)
        
        # Кнопки
        btn_frame = tk.Frame(self.root, bg="#1a1a1a")
        btn_frame.pack(pady=20)
        
        encrypt_btn = tk.Button(btn_frame, text="🔒 ЗАШИФРОВАТЬ", 
                               font=("Consolas", 14, "bold"),
                               bg="#003300", fg="white",
                               activebackground="#005500", activeforeground="white",
                               relief="flat", width=15,
                               cursor="hand2", command=self.encrypt)
        encrypt_btn.pack(side="left", padx=5)
        
        decrypt_btn = tk.Button(btn_frame, text="🔓 РАСШИФРОВАТЬ", 
                               font=("Consolas", 14, "bold"),
                               bg="#330000", fg="white",
                               activebackground="#550000", activeforeground="white",
                               relief="flat", width=15,
                               cursor="hand2", command=self.decrypt)
        decrypt_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(btn_frame, text="🗑 ОЧИСТИТЬ", 
                             font=("Consolas", 14),
                             bg="#333333", fg="white",
                             activebackground="#555555", activeforeground="white",
                             relief="flat", width=12,
                             cursor="hand2", command=self.clear)
        clear_btn.pack(side="left", padx=5)
        
        # Файловые операции
        file_frame = tk.Frame(self.root, bg="#1a1a1a")
        file_frame.pack(pady=10)
        
        load_btn = tk.Button(file_frame, text="📂 ЗАГРУЗИТЬ ФАЙЛ", 
                            font=("Consolas", 12),
                            bg="#1a1a1a", fg="white",
                            activebackground="#333333", activeforeground="white",
                            relief="flat", width=18,
                            cursor="hand2", command=self.load_file)
        load_btn.pack(side="left", padx=5)
        
        save_btn = tk.Button(file_frame, text="💾 СОХРАНИТЬ РЕЗУЛЬТАТ", 
                            font=("Consolas", 12),
                            bg="#1a1a1a", fg="white",
                            activebackground="#333333", activeforeground="white",
                            relief="flat", width=20,
                            cursor="hand2", command=self.save_result)
        save_btn.pack(side="left", padx=5)
    
    def caesar_cipher(self, text, shift, encrypt=True):
        """Шифр Цезаря"""
        if not encrypt:
            shift = -shift
        
        result = []
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                result.append(chr((ord(char) - base + shift) % 26 + base))
            else:
                result.append(char)
        return ''.join(result)
    
    def xor_cipher(self, text, key):
        """XOR шифрование"""
        result = []
        key_len = len(key)
        for i, char in enumerate(text):
            key_char = key[i % key_len]
            result.append(chr(ord(char) ^ ord(key_char)))
        return ''.join(result)
    
    def encrypt(self):
        text = self.input_text.get(1.0, "end").strip()
        if not text:
            messagebox.showwarning("Внимание", "Введите текст для шифрования")
            return
        
        method = self.method_var.get()
        key = self.key_entry.get()
        
        try:
            if method == "caesar":
                shift = int(key)
                result = self.caesar_cipher(text, shift, encrypt=True)
            else:  # xor
                if not key:
                    messagebox.showwarning("Внимание", "Введите ключ для XOR шифрования")
                    return
                result = self.xor_cipher(text, key)
            
            self.output_text.delete(1.0, "end")
            self.output_text.insert(1.0, result)
        except ValueError:
            messagebox.showerror("Ошибка", "Для шифра Цезаря ключ должен быть числом")
    
    def decrypt(self):
        text = self.input_text.get(1.0, "end").strip()
        if not text:
            messagebox.showwarning("Внимание", "Введите текст для расшифрования")
            return
        
        method = self.method_var.get()
        key = self.key_entry.get()
        
        try:
            if method == "caesar":
                shift = int(key)
                result = self.caesar_cipher(text, shift, encrypt=False)
            else:  # xor
                if not key:
                    messagebox.showwarning("Внимание", "Введите ключ для XOR расшифрования")
                    return
                result = self.xor_cipher(text, key)
            
            self.output_text.delete(1.0, "end")
            self.output_text.insert(1.0, result)
        except ValueError:
            messagebox.showerror("Ошибка", "Для шифра Цезаря ключ должен быть числом")
    
    def clear(self):
        self.input_text.delete(1.0, "end")
        self.output_text.delete(1.0, "end")
    
    def load_file(self):
        path = filedialog.askopenfilename(filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")])
        if path:
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.input_text.delete(1.0, "end")
                self.input_text.insert(1.0, content)
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить файл:\n{e}")
    
    def save_result(self):
        result = self.output_text.get(1.0, "end").strip()
        if not result:
            messagebox.showwarning("Внимание", "Нет результата для сохранения")
            return
        
        path = filedialog.asksaveasfilename(defaultextension=".txt",
                                           filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")])
        if path:
            try:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(result)
                messagebox.showinfo("Успех", "Файл сохранен!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TextCipher(root)
    root.mainloop()
