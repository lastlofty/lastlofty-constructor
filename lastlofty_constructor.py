#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lastlofty Constructor - Персональная библиотека программ и инструментов
Автор: AI Assistant
Версия: 1.0
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import json
import os
import subprocess
import sys
import random
import time

# Конфигурация
USER_DATA = {
    "username": "Lastlofty",
    "password": "!Lastlofty!_asgart"
}

PROGRAMS_FILE = "programs.json"
APP_WIDTH = 1920
APP_HEIGHT = 1080

class BinarySmileApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lastlofty Constructor")
        self.root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}+0+0")
        self.root.configure(bg="black")
        self.root.overrideredirect(True)  # Без рамок
        
        # Данные программ
        self.programs = self.load_programs()
        
        # Переменные для перетаскивания окна
        self.offset_x = 0
        self.offset_y = 0
        
        # Анимация
        self.animation_running = False
        self.binary_cells = []
        
        # Текущий экран
        self.current_frame = None
        
        # Показываем экран входа
        self.show_login_screen()
    
    def load_programs(self):
        """Загрузка списка программ"""
        if os.path.exists(PROGRAMS_FILE):
            try:
                with open(PROGRAMS_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_programs(self):
        """Сохранение списка программ"""
        with open(PROGRAMS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.programs, f, ensure_ascii=False, indent=2)
    
    def clear_screen(self):
        """Очистка экрана"""
        if self.current_frame:
            self.current_frame.destroy()
        self.animation_running = False
    
    def create_binary_background(self, parent):
        """Создание анимированного бинарного фона с улыбкой"""
        canvas = tk.Canvas(parent, width=APP_WIDTH, height=APP_HEIGHT, 
                          bg="black", highlightthickness=0)
        canvas.place(x=0, y=0)
        
        # Параметры улыбки
        center_x = APP_WIDTH // 2
        center_y = APP_HEIGHT // 2 - 100
        
        # Создаем сетку бинарных цифр
        self.binary_cells = []
        cell_size = 20
        
        # Определяем форму улыбки
        smile_points = set()
        
        # Глаза (две точки)
        for dx, dy in [(-80, -60), (80, -60)]:
            for i in range(-15, 16):
                for j in range(-15, 16):
                    if i*i + j*j <= 225:
                        x = center_x + dx + i * cell_size
                        y = center_y + dy + j * cell_size
                        smile_points.add((x // cell_size, y // cell_size))
        
        # Улыбка (дуга)
        for angle in range(-70, 71, 2):
            x = int(center_x + 200 * (angle / 70))
            y = int(center_y + 80 + 60 * (1 - (angle/70)**2) ** 0.5)
            for r in range(-5, 6):
                smile_points.add(((x + r*3) // cell_size, y // cell_size))
        
        # Рисуем сетку
        for row in range(0, APP_HEIGHT // cell_size + 1):
            for col in range(0, APP_WIDTH // cell_size + 1):
                x = col * cell_size
                y = row * cell_size
                
                # Проверяем, является ли точка частью улыбки
                is_smile = (col, row) in smile_points
                
                if is_smile:
                    value = random.choice(['1', '0'])
                    text = canvas.create_text(x + cell_size//2, y + cell_size//2,
                                             text=value, fill="white",
                                             font=("Consolas", 12, "bold"))
                    self.binary_cells.append((text, canvas))
        
        # Запускаем анимацию
        self.animation_running = True
        self.animate_binary()
        
        return canvas
    
    def animate_binary(self):
        """Анимация бинарных цифр"""
        if not self.animation_running or not self.binary_cells:
            return
        
        # Меняем случайные 10% цифр
        for _ in range(max(1, len(self.binary_cells) // 10)):
            idx = random.randint(0, len(self.binary_cells) - 1)
            text_id, canvas = self.binary_cells[idx]
            new_value = random.choice(['1', '0'])
            canvas.itemconfig(text_id, text=new_value)
        
        # Повторяем через 100 мс
        self.root.after(100, self.animate_binary)
    
    def show_login_screen(self):
        """Экран входа"""
        self.clear_screen()
        
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        self.current_frame = frame
        
        # Заголовок
        title = tk.Label(frame, text="Lastlofty Constructor", 
                        font=("Consolas", 36, "bold"),
                        fg="white", bg="black")
        title.pack(pady=50)
        
        # Поле логина
        login_frame = tk.Frame(frame, bg="black")
        login_frame.pack(pady=20)
        
        tk.Label(login_frame, text="Пользователь:", 
                font=("Consolas", 14),
                fg="white", bg="black").pack(anchor="w")
        
        username_entry = tk.Entry(login_frame, font=("Consolas", 14),
                                 bg="#1a1a1a", fg="white",
                                 insertbackground="white",
                                 relief="flat", width=30)
        username_entry.pack(pady=5)
        username_entry.insert(0, "Lastlofty")
        
        # Поле пароля
        tk.Label(login_frame, text="Пароль:", 
                font=("Consolas", 14),
                fg="white", bg="black").pack(anchor="w", pady=(20, 0))
        
        password_entry = tk.Entry(login_frame, font=("Consolas", 14),
                                 bg="#1a1a1a", fg="white",
                                 insertbackground="white",
                                 relief="flat", width=30, show="*")
        password_entry.pack(pady=5)
        
        # Кнопка входа
        def login():
            if (username_entry.get() == USER_DATA["username"] and 
                password_entry.get() == USER_DATA["password"]):
                self.show_main_screen()
            else:
                messagebox.showerror("Ошибка", "Неверный логин или пароль")
        
        login_btn = tk.Button(frame, text="ВОЙТИ", font=("Consolas", 16, "bold"),
                             bg="white", fg="black",
                             activebackground="#cccccc", activeforeground="black",
                             relief="flat", width=20, height=2,
                             cursor="hand2", command=login)
        login_btn.pack(pady=40)
        
        # Привязка Enter
        password_entry.bind("<Return>", lambda e: login())
        
        # Кнопка закрытия
        close_btn = tk.Button(self.root, text="✕", font=("Consolas", 16),
                             bg="black", fg="white",
                             activebackground="#330000", activeforeground="white",
                             relief="flat", width=3, height=1,
                             cursor="hand2", command=self.root.destroy)
        close_btn.place(relx=1.0, x=-40, y=10)
    
    def show_main_screen(self):
        """Главный экран"""
        self.clear_screen()
        
        # Создаем фон с улыбкой
        self.create_binary_background(self.root)
        
        # Фрейм для контента (поверх фона)
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.65, anchor="center")
        self.current_frame = frame
        
        # Приветствие
        greeting = tk.Label(frame, text="Приветствую", 
                           font=("Consolas", 48, "bold"),
                           fg="white", bg="black")
        greeting.pack(pady=30)
        
        # Кнопки
        btn_width = 30
        btn_height = 2
        btn_font = ("Consolas", 16, "bold")
        
        # Кнопка "Использовать программу"
        use_btn = tk.Button(frame, text="▶ ИСПОЛЬЗОВАТЬ ПРОГРАММУ", 
                           font=btn_font,
                           bg="white", fg="black",
                           activebackground="#cccccc", activeforeground="black",
                           relief="flat", width=btn_width, height=btn_height,
                           cursor="hand2", command=self.show_programs_list)
        use_btn.pack(pady=15)
        
        # Кнопка "Загрузить программу"
        load_btn = tk.Button(frame, text="⬆ ЗАГРУЗИТЬ ПРОГРАММУ", 
                            font=btn_font,
                            bg="white", fg="black",
                            activebackground="#cccccc", activeforeground="black",
                            relief="flat", width=btn_width, height=btn_height,
                            cursor="hand2", command=self.show_load_program)
        load_btn.pack(pady=15)
        
        # Кнопка "Выход"
        exit_btn = tk.Button(frame, text="⏻ ВЫХОД", 
                            font=btn_font,
                            bg="#330000", fg="white",
                            activebackground="#550000", activeforeground="white",
                            relief="flat", width=btn_width, height=btn_height,
                            cursor="hand2", command=self.show_goodbye)
        exit_btn.pack(pady=15)
        
        # Кнопка управления окном
        self.create_window_controls()
    
    def create_window_controls(self):
        """Создание кнопок управления окном"""
        # Кнопка закрытия
        close_btn = tk.Button(self.root, text="✕", font=("Consolas", 14),
                             bg="black", fg="white",
                             activebackground="#330000", activeforeground="white",
                             relief="flat", width=3, height=1,
                             cursor="hand2", command=self.root.destroy)
        close_btn.place(relx=1.0, x=-40, y=10)
        
        # Кнопка сворачивания
        min_btn = tk.Button(self.root, text="−", font=("Consolas", 14),
                           bg="black", fg="white",
                           activebackground="#333333", activeforeground="white",
                           relief="flat", width=3, height=1,
                           cursor="hand2", command=self.root.iconify)
        min_btn.place(relx=1.0, x=-80, y=10)
        
        # Перетаскивание окна
        def start_move(event):
            self.offset_x = event.x
            self.offset_y = event.y
        
        def do_move(event):
            x = self.root.winfo_x() + event.x - self.offset_x
            y = self.root.winfo_y() + event.y - self.offset_y
            self.root.geometry(f"+{x}+{y}")
        
        title_bar = tk.Frame(self.root, bg="black", height=40)
        title_bar.place(x=0, y=0, relwidth=1)
        title_bar.bind("<Button-1>", start_move)
        title_bar.bind("<B1-Motion>", do_move)
    
    def show_programs_list(self):
        """Список доступных программ"""
        self.clear_screen()
        
        # Фон
        canvas = tk.Canvas(self.root, width=APP_WIDTH, height=APP_HEIGHT, 
                          bg="black", highlightthickness=0)
        canvas.place(x=0, y=0)
        
        # Фрейм для контента
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        self.current_frame = frame
        
        # Заголовок
        title = tk.Label(frame, text="ДОСТУПНЫЕ ПРОГРАММЫ", 
                        font=("Consolas", 36, "bold"),
                        fg="white", bg="black")
        title.pack(pady=30)
        
        # Список программ
        if not self.programs:
            no_prog = tk.Label(frame, text="Нет загруженных программ", 
                              font=("Consolas", 18),
                              fg="#666666", bg="black")
            no_prog.pack(pady=50)
        else:
            # Создаем скроллируемый список
            list_frame = tk.Frame(frame, bg="black")
            list_frame.pack(pady=20)
            
            scrollbar = tk.Scrollbar(list_frame, bg="#1a1a1a")
            scrollbar.pack(side="right", fill="y")
            
            listbox = tk.Listbox(list_frame, font=("Consolas", 14),
                                bg="#1a1a1a", fg="white",
                                selectbackground="white", selectforeground="black",
                                width=50, height=15,
                                yscrollcommand=scrollbar.set)
            listbox.pack(side="left")
            scrollbar.config(command=listbox.yview)
            
            for name in self.programs.keys():
                listbox.insert("end", f"  {name}")
            
            # Кнопка запуска
            def run_selected():
                selection = listbox.curselection()
                if selection:
                    idx = selection[0]
                    name = listbox.get(idx).strip()
                    self.run_program(name)
            
            run_btn = tk.Button(frame, text="▶ ЗАПУСТИТЬ", 
                               font=("Consolas", 16, "bold"),
                               bg="white", fg="black",
                               activebackground="#cccccc", activeforeground="black",
                               relief="flat", width=20, height=2,
                               cursor="hand2", command=run_selected)
            run_btn.pack(pady=20)
        
        # Кнопка назад
        back_btn = tk.Button(frame, text="← НАЗАД", 
                            font=("Consolas", 14),
                            bg="#1a1a1a", fg="white",
                            activebackground="#333333", activeforeground="white",
                            relief="flat", width=15, height=1,
                            cursor="hand2", command=self.show_main_screen)
        back_btn.pack(pady=20)
        
        self.create_window_controls()
    
    def run_program(self, name):
        """Запуск программы"""
        if name in self.programs:
            prog_path = self.programs[name]["path"]
            prog_type = self.programs[name]["type"]
            
            try:
                if prog_type == "python":
                    subprocess.Popen([sys.executable, prog_path])
                elif prog_type == "executable":
                    subprocess.Popen([prog_path])
                else:
                    if sys.platform == "win32":
                        os.startfile(prog_path)
                    else:
                        subprocess.Popen(["xdg-open", prog_path])
                messagebox.showinfo("Успех", f"Программа '{name}' запущена!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось запустить: {e}")
    
    def show_load_program(self):
        """Экран загрузки программы"""
        self.clear_screen()
        
        # Фон
        canvas = tk.Canvas(self.root, width=APP_WIDTH, height=APP_HEIGHT, 
                          bg="black", highlightthickness=0)
        canvas.place(x=0, y=0)
        
        # Фрейм для контента
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        self.current_frame = frame
        
        # Заголовок
        title = tk.Label(frame, text="ЗАГРУЗКА ПРОГРАММЫ", 
                        font=("Consolas", 36, "bold"),
                        fg="white", bg="black")
        title.pack(pady=30)
        
        # Поле имени
        name_frame = tk.Frame(frame, bg="black")
        name_frame.pack(pady=20)
        
        tk.Label(name_frame, text="Название программы:", 
                font=("Consolas", 14),
                fg="white", bg="black").pack(anchor="w")
        
        name_entry = tk.Entry(name_frame, font=("Consolas", 14),
                             bg="#1a1a1a", fg="white",
                             insertbackground="white",
                             relief="flat", width=40)
        name_entry.pack(pady=5)
        
        # Поле пути
        path_frame = tk.Frame(frame, bg="black")
        path_frame.pack(pady=20)
        
        tk.Label(path_frame, text="Путь к файлу:", 
                font=("Consolas", 14),
                fg="white", bg="black").pack(anchor="w")
        
        path_entry = tk.Entry(path_frame, font=("Consolas", 14),
                             bg="#1a1a1a", fg="white",
                             insertbackground="white",
                             relief="flat", width=40)
        path_entry.pack(pady=5, side="left")
        
        def browse_file():
            filetypes = [
                ("Python файлы", "*.py"),
                ("Исполняемые файлы", "*.exe"),
                ("Все файлы", "*.*")
            ]
            path = filedialog.askopenfilename(filetypes=filetypes)
            if path:
                path_entry.delete(0, "end")
                path_entry.insert(0, path)
                # Автозаполнение имени
                if not name_entry.get():
                    name = os.path.splitext(os.path.basename(path))[0]
                    name_entry.insert(0, name)
        
        browse_btn = tk.Button(path_frame, text="Обзор...", 
                              font=("Consolas", 12),
                              bg="#333333", fg="white",
                              activebackground="#555555", activeforeground="white",
                              relief="flat", width=10,
                              cursor="hand2", command=browse_file)
        browse_btn.pack(pady=5, padx=10, side="left")
        
        # Кнопка загрузки
        def load_program():
            name = name_entry.get().strip()
            path = path_entry.get().strip()
            
            if not name or not path:
                messagebox.showerror("Ошибка", "Заполните все поля")
                return
            
            if not os.path.exists(path):
                messagebox.showerror("Ошибка", "Файл не найден")
                return
            
            # Определяем тип
            ext = os.path.splitext(path)[1].lower()
            if ext == ".py":
                prog_type = "python"
            elif ext == ".exe":
                prog_type = "executable"
            else:
                prog_type = "other"
            
            # Сохраняем
            self.programs[name] = {
                "path": path,
                "type": prog_type,
                "added": time.strftime("%Y-%m-%d %H:%M:%S")
            }
            self.save_programs()
            
            messagebox.showinfo("Успех", f"Программа '{name}' загружена!")
            self.show_main_screen()
        
        load_btn = tk.Button(frame, text="⬆ ЗАГРУЗИТЬ", 
                            font=("Consolas", 16, "bold"),
                            bg="white", fg="black",
                            activebackground="#cccccc", activeforeground="black",
                            relief="flat", width=20, height=2,
                            cursor="hand2", command=load_program)
        load_btn.pack(pady=40)
        
        # Кнопка назад
        back_btn = tk.Button(frame, text="← НАЗАД", 
                            font=("Consolas", 14),
                            bg="#1a1a1a", fg="white",
                            activebackground="#333333", activeforeground="white",
                            relief="flat", width=15, height=1,
                            cursor="hand2", command=self.show_main_screen)
        back_btn.pack(pady=20)
        
        self.create_window_controls()
    
    def show_goodbye(self):
        """Экран прощания"""
        self.clear_screen()
        
        # Создаем фон с улыбкой
        self.create_binary_background(self.root)
        
        # Фрейм для контента
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.65, anchor="center")
        self.current_frame = frame
        
        # Прощание
        goodbye = tk.Label(frame, text="До свидания", 
                          font=("Consolas", 48, "bold"),
                          fg="white", bg="black")
        goodbye.pack(pady=50)
        
        # Закрытие через 2 секунды
        self.root.after(2000, self.root.destroy)

# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    app = BinarySmileApp(root)
    root.mainloop()
