#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Конвертер файлов для Lastlofty Constructor
Конвертация текста между различными форматами
"""

import tkinter as tk
from tkinter import messagebox, filedialog
import base64
import binascii
import json

class FileConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("File Converter - Конвертер файлов")
        self.root.geometry("800x600")
        self.root.configure(bg="#1a1a1a")
        
        # Заголовок
        title = tk.Label(self.root, text="◈ КОНВЕРТЕР ФАЙЛОВ ◈", 
                        font=("Consolas", 24, "bold"),
                        fg="white", bg="#1a1a1a")
        title.pack(pady=15)
        
        # Выбор направления конвертации
        convert_frame = tk.Frame(self.root, bg="#1a1a1a")
        convert_frame.pack(pady=10)
        
        tk.Label(convert_frame, text="Конвертировать:", 
                font=("Consolas", 12),
                fg="white", bg="#1a1a1a").pack(side="left", padx=5)
        
        self.convert_var = tk.StringVar(value="text_to_base64")
        
        conversions = [
            ("Текст → Base64", "text_to_base64"),
            ("Base64 → Текст", "base64_to_text"),
            ("Текст → HEX", "text_to_hex"),
            ("HEX → Текст", "hex_to_text"),
            ("Текст → Binary", "text_to_binary"),
            ("Binary → Текст", "binary_to_text"),
        ]
        
        self.convert_menu = tk.OptionMenu(convert_frame, self.convert_var, 
                                         *[c[1] for c in conversions])
        self.convert_menu.config(font=("Consolas", 11),
                                bg="#333333", fg="white",
                                activebackground="#555555", activeforeground="white",
                                relief="flat", width=20)
        self.convert_menu["menu"].config(bg="#333333", fg="white",
                                        activebackground="#555555", activeforeground="white")
        self.convert_menu.pack(side="left", padx=10)
        
        # Текстовые поля
        text_frame = tk.Frame(self.root, bg="#1a1a1a")
        text_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Входной текст
        input_frame = tk.Frame(text_frame, bg="#1a1a1a")
        input_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        tk.Label(input_frame, text="ВХОД", 
                font=("Consolas", 12, "bold"),
                fg="#888888", bg="#1a1a1a").pack(anchor="w")
        
        self.input_text = tk.Text(input_frame, wrap="word", 
                                 bg="#0a0a0a", fg="white",
                                 insertbackground="white",
                                 font=("Consolas", 11),
                                 padx=10, pady=10, height=12)
        self.input_text.pack(fill="both", expand=True)
        
        # Выходной текст
        output_frame = tk.Frame(text_frame, bg="#1a1a1a")
        output_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        tk.Label(output_frame, text="ВЫХОД", 
                font=("Consolas", 12, "bold"),
                fg="#888888", bg="#1a1a1a").pack(anchor="w")
        
        self.output_text = tk.Text(output_frame, wrap="word", 
                                  bg="#0a0a0a", fg="#33ff33",
                                  insertbackground="white",
                                  font=("Consolas", 11),
                                  padx=10, pady=10, height=12)
        self.output_text.pack(fill="both", expand=True)
        
        # Кнопки
        btn_frame = tk.Frame(self.root, bg="#1a1a1a")
        btn_frame.pack(pady=15)
        
        convert_btn = tk.Button(btn_frame, text="🔄 КОНВЕРТИРОВАТЬ", 
                               font=("Consolas", 14, "bold"),
                               bg="white", fg="black",
                               activebackground="#cccccc", activeforeground="black",
                               relief="flat", width=18,
                               cursor="hand2", command=self.convert)
        convert_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(btn_frame, text="🗑 ОЧИСТИТЬ", 
                             font=("Consolas", 14),
                             bg="#333333", fg="white",
                             activebackground="#555555", activeforeground="white",
                             relief="flat", width=12,
                             cursor="hand2", command=self.clear)
        clear_btn.pack(side="left", padx=5)
        
        copy_btn = tk.Button(btn_frame, text="📋 КОПИРОВАТЬ", 
                            font=("Consolas", 14),
                            bg="#333333", fg="white",
                            activebackground="#555555", activeforeground="white",
                            relief="flat", width=14,
                            cursor="hand2", command=self.copy_output)
        copy_btn.pack(side="left", padx=5)
        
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
        
        # Статус
        self.status_label = tk.Label(self.root, text="Готов", 
                                    font=("Consolas", 10),
                                    fg="#666666", bg="#1a1a1a")
        self.status_label.pack(pady=5)
    
    def convert(self):
        text = self.input_text.get(1.0, "end").strip()
        if not text:
            messagebox.showwarning("Внимание", "Введите данные для конвертации")
            return
        
        method = self.convert_var.get()
        
        try:
            if method == "text_to_base64":
                result = base64.b64encode(text.encode('utf-8')).decode('utf-8')
            elif method == "base64_to_text":
                result = base64.b64decode(text.encode('utf-8')).decode('utf-8')
            elif method == "text_to_hex":
                result = text.encode('utf-8').hex()
            elif method == "hex_to_text":
                result = bytes.fromhex(text).decode('utf-8')
            elif method == "text_to_binary":
                result = ' '.join(format(ord(c), '08b') for c in text)
            elif method == "binary_to_text":
                binary_chars = text.replace(' ', '').replace('\n', '')
                result = ''.join(chr(int(binary_chars[i:i+8], 2)) 
                               for i in range(0, len(binary_chars), 8))
            else:
                result = "Неизвестный метод конвертации"
            
            self.output_text.delete(1.0, "end")
            self.output_text.insert(1.0, result)
            self.status_label.config(text=f"Конвертация выполнена: {method}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка конвертации:\n{e}")
            self.status_label.config(text="Ошибка конвертации")
    
    def clear(self):
        self.input_text.delete(1.0, "end")
        self.output_text.delete(1.0, "end")
        self.status_label.config(text="Очищено")
    
    def copy_output(self):
        result = self.output_text.get(1.0, "end").strip()
        if result:
            self.root.clipboard_clear()
            self.root.clipboard_append(result)
            self.status_label.config(text="Скопировано в буфер обмена")
        else:
            messagebox.showwarning("Внимание", "Нет данных для копирования")
    
    def load_file(self):
        path = filedialog.askopenfilename(filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")])
        if path:
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.input_text.delete(1.0, "end")
                self.input_text.insert(1.0, content)
                self.status_label.config(text=f"Загружен: {path}")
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
                self.status_label.config(text=f"Сохранен: {path}")
                messagebox.showinfo("Успех", "Файл сохранен!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = FileConverter(root)
    root.mainloop()
