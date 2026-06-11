#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lastlofty Constructor PRO - Персональная библиотека программ и инструментов
Улучшенная версия с расширенным функционалом
Автор: AI Assistant
Версия: 2.0
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import json
import os
import subprocess
import sys
import random
import time
import threading
from datetime import datetime

# Конфигурация
USER_DATA = {
    "username": "Lastlofty",
    "password": "!Lastlofty!_asgart"
}

PROGRAMS_FILE = "programs.json"
SETTINGS_FILE = "settings.json"
APP_WIDTH = 1920
APP_HEIGHT = 1080

class BinarySmileApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lastlofty Constructor PRO")
        self.root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}+0+0")
        self.root.configure(bg="black")
        self.root.overrideredirect(True)
        
        # Настройки
        self.settings = self.load_settings()
        
        # Данные программ
        self.programs = self.load_programs()
        
        # Переменные
        self.offset_x = 0
        self.offset_y = 0
        self.animation_running = False
        self.binary_cells = []
        self.current_frame = None
        self.canvas = None
        
        # Статистика
        self.session_start = time.time()
        
        # Показываем экран входа
        self.show_login_screen()
    
    def load_settings(self):
        """Загрузка настроек"""
        if os.path.exists(SETTINGS_FILE):
            try:
                with open(SETTINGS_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        return {
            "animation_speed": 100,
            "cell_size": 20,
            "theme": "dark"
        }
    
    def save_settings(self):
        """Сохранение настроек"""
        with open(SETTINGS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.settings, f, ensure_ascii=False, indent=2)
    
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
        if self.canvas:
            self.canvas.destroy()
        self.animation_running = False
        self.binary_cells = []
    
    def create_binary_background(self, parent, with_smile=True):
        """Создание анимированного бинарного фона с улыбкой"""
        self.canvas = tk.Canvas(parent, width=APP_WIDTH, height=APP_HEIGHT, 
                               bg="black", highlightthickness=0)
        self.canvas.place(x=0, y=0)
        
        cell_size = self.settings.get("cell_size", 20)
        
        # Определяем форму улыбки
        smile_points = set()
        
        if with_smile:
            # Центр экрана (в пикселях)
            center_x = APP_WIDTH // 2
            center_y = APP_HEIGHT // 2 - 50
            
            # === ГЛАЗА (два круга) ===
            eye_radius = 9  # радиус глаза в ячейках
            eye_offset_x = 14  # отступ от центра в ячейках
            eye_offset_y = 8   # отступ вверх от центра
            
            for eye_dx in [-eye_offset_x, eye_offset_x]:
                eye_cx = (center_x // cell_size) + eye_dx
                eye_cy = (center_y // cell_size) - eye_offset_y
                
                for row in range(-eye_radius, eye_radius + 1):
                    for col in range(-eye_radius, eye_radius + 1):
                        if row*row + col*col <= eye_radius*eye_radius:
                            smile_points.add((eye_cx + col, eye_cy + row))
            
            # === УЛЫБКА (полукруг вниз) ===
            smile_center_x = center_x // cell_size
            smile_center_y = center_y // cell_size + 5
            smile_radius = 28  # радиус улыбки
            
            # Рисуем полукруг (нижняя половина)
            for angle in range(0, 181, 2):  # от 0 до 180 градусов
                rad = 3.14159 * angle / 180
                x = int(smile_center_x + smile_radius * (angle / 90 - 1))
                y = int(smile_center_y + smile_radius * (1 - abs(angle/90 - 1))**0.5 * 0.6)
                
                # Толщина линии
                for dy in range(4):
                    for dx in range(-1, 2):
                        smile_points.add((x + dx, y + dy))
        
        # Рисуем сетку
        self.binary_cells = []
        cols = APP_WIDTH // cell_size + 1
        rows = APP_HEIGHT // cell_size + 1
        
        for row in range(rows):
            for col in range(cols):
                x = col * cell_size + cell_size // 2
                y = row * cell_size + cell_size // 2
                
                is_smile = (col, row) in smile_points
                
                if is_smile:
                    # Улыбка - яркие белые цифры
                    value = random.choice(['1', '0'])
                    text = self.canvas.create_text(
                        x, y, text=value, fill="white",
                        font=("Consolas", 14, "bold")
                    )
                    self.binary_cells.append((text, self.canvas, True))
                elif random.random() < 0.015:  # 1.5% фоновых цифр
                    # Фон - тусклые цифры
                    value = random.choice(['1', '0'])
                    text = self.canvas.create_text(
                        x, y, text=value, fill="#222222",
                        font=("Consolas", 10, "normal")
                    )
                    self.binary_cells.append((text, self.canvas, False))
        
        # Запускаем анимацию
        self.animation_running = True
        self.animate_binary()
        
        return self.canvas
    
    def animate_binary(self):
        """Анимация бинарных цифр"""
        if not self.animation_running or not self.binary_cells:
            return
        
        speed = self.settings.get("animation_speed", 100)
        
        # Меняем случайные цифры
        for text_id, canvas, is_smile in self.binary_cells:
            if is_smile:
                # Улыбка меняется чаще
                if random.random() < 0.3:
                    new_value = random.choice(['1', '0'])
                    canvas.itemconfig(text_id, text=new_value)
            else:
                # Фон меняется реже
                if random.random() < 0.05:
                    new_value = random.choice(['1', '0'])
                    canvas.itemconfig(text_id, text=new_value)
        
        self.root.after(speed, self.animate_binary)
    
    def show_login_screen(self):
        """Экран входа"""
        self.clear_screen()
        
        # Фон
        self.create_binary_background(self.root, with_smile=False)
        
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        self.current_frame = frame
        
        # Заголовок с эффектом свечения
        title_frame = tk.Frame(frame, bg="black")
        title_frame.pack(pady=30)
        
        title = tk.Label(title_frame, text="◈ Lastlofty Constructor ◈", 
                        font=("Consolas", 42, "bold"),
                        fg="white", bg="black")
        title.pack()
        
        subtitle = tk.Label(title_frame, text="ПЕРСОНАЛЬНАЯ БИБЛИОТЕКА ПРОГРАММ", 
                           font=("Consolas", 12),
                           fg="#666666", bg="black")
        subtitle.pack(pady=10)
        
        # Поле логина
        login_frame = tk.Frame(frame, bg="black", padx=50, pady=30)
        login_frame.pack(pady=20)
        
        # Стилизованные поля ввода
        tk.Label(login_frame, text="ПОЛЬЗОВАТЕЛЬ", 
                font=("Consolas", 11),
                fg="#888888", bg="black").pack(anchor="w", padx=5)
        
        username_entry = tk.Entry(login_frame, font=("Consolas", 16),
                                 bg="#0a0a0a", fg="white",
                                 insertbackground="white",
                                 relief="solid", width=30,
                                 highlightbackground="#333333",
                                 highlightcolor="white",
                                 highlightthickness=1)
        username_entry.pack(pady=5, ipady=5)
        username_entry.insert(0, "Lastlofty")
        
        tk.Label(login_frame, text="ПАРОЛЬ", 
                font=("Consolas", 11),
                fg="#888888", bg="black").pack(anchor="w", padx=5, pady=(20, 0))
        
        password_entry = tk.Entry(login_frame, font=("Consolas", 16),
                                 bg="#0a0a0a", fg="white",
                                 insertbackground="white",
                                 relief="solid", width=30, show="●",
                                 highlightbackground="#333333",
                                 highlightcolor="white",
                                 highlightthickness=1)
        password_entry.pack(pady=5, ipady=5)
        
        # Статус
        status_label = tk.Label(frame, text="", 
                               font=("Consolas", 12),
                               fg="#ff3333", bg="black")
        status_label.pack(pady=10)
        
        # Кнопка входа
        def login():
            if (username_entry.get() == USER_DATA["username"] and 
                password_entry.get() == USER_DATA["password"]):
                status_label.config(text="✓ Доступ разрешен", fg="#33ff33")
                self.root.after(500, self.show_main_screen)
            else:
                status_label.config(text="✗ Неверный логин или пароль")
                password_entry.delete(0, "end")
        
        login_btn = tk.Button(frame, text="ВОЙТИ В СИСТЕМУ", font=("Consolas", 16, "bold"),
                             bg="white", fg="black",
                             activebackground="#cccccc", activeforeground="black",
                             relief="flat", width=25, height=2,
                             cursor="hand2", command=login)
        login_btn.pack(pady=30)
        
        # Привязка Enter
        password_entry.bind("<Return>", lambda e: login())
        username_entry.bind("<Return>", lambda e: password_entry.focus())
        
        # Кнопка закрытия
        self.create_window_controls()
    
    def show_main_screen(self):
        """Главный экран"""
        self.clear_screen()
        
        # Создаем фон с улыбкой
        self.create_binary_background(self.root, with_smile=True)
        
        # Фрейм для контента (поверх фона)
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.7, anchor="center")
        self.current_frame = frame
        
        # Приветствие с анимацией
        greeting = tk.Label(frame, text="Приветствую, Lastlofty", 
                           font=("Consolas", 42, "bold"),
                           fg="white", bg="black")
        greeting.pack(pady=20)
        
        # Информация о системе
        info_frame = tk.Frame(frame, bg="black")
        info_frame.pack(pady=10)
        
        prog_count = len(self.programs)
        info_text = f"Загружено программ: {prog_count} | Сессия: {datetime.now().strftime('%H:%M')}"
        info_label = tk.Label(info_frame, text=info_text, 
                             font=("Consolas", 11),
                             fg="#666666", bg="black")
        info_label.pack()
        
        # Разделитель
        separator = tk.Frame(frame, bg="#333333", height=1, width=500)
        separator.pack(pady=20)
        
        # Кнопки меню
        btn_frame = tk.Frame(frame, bg="black")
        btn_frame.pack(pady=20)
        
        btn_width = 35
        btn_height = 2
        btn_font = ("Consolas", 14, "bold")
        
        # Кнопка "Использовать программу"
        use_btn = tk.Button(btn_frame, text="▶  ИСПОЛЬЗОВАТЬ ПРОГРАММУ", 
                           font=btn_font,
                           bg="#1a1a1a", fg="white",
                           activebackground="#333333", activeforeground="white",
                           relief="flat", width=btn_width, height=btn_height,
                           cursor="hand2", command=self.show_programs_list)
        use_btn.pack(pady=8)
        
        # Кнопка "Загрузить программу"
        load_btn = tk.Button(btn_frame, text="⬆  ЗАГРУЗИТЬ ПРОГРАММУ", 
                            font=btn_font,
                            bg="#1a1a1a", fg="white",
                            activebackground="#333333", activeforeground="white",
                            relief="flat", width=btn_width, height=btn_height,
                            cursor="hand2", command=self.show_load_program)
        load_btn.pack(pady=8)
        
        # Кнопка "Управление программами"
        manage_btn = tk.Button(btn_frame, text="⚙  УПРАВЛЕНИЕ ПРОГРАММАМИ", 
                              font=btn_font,
                              bg="#1a1a1a", fg="white",
                              activebackground="#333333", activeforeground="white",
                              relief="flat", width=btn_width, height=btn_height,
                              cursor="hand2", command=self.show_manage_programs)
        manage_btn.pack(pady=8)
        
        # Кнопка "Настройки"
        settings_btn = tk.Button(btn_frame, text="◈  НАСТРОЙКИ", 
                                font=btn_font,
                                bg="#1a1a1a", fg="white",
                                activebackground="#333333", activeforeground="white",
                                relief="flat", width=btn_width, height=btn_height,
                                cursor="hand2", command=self.show_settings)
        settings_btn.pack(pady=8)
        
        # Кнопка "Выход"
        exit_btn = tk.Button(btn_frame, text="⏻  ВЫХОД", 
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
        controls_frame = tk.Frame(self.root, bg="black")
        controls_frame.place(relx=1.0, x=-100, y=10)
        
        # Кнопка сворачивания
        min_btn = tk.Button(controls_frame, text="−", font=("Consolas", 14),
                           bg="black", fg="white",
                           activebackground="#333333", activeforeground="white",
                           relief="flat", width=3, height=1,
                           cursor="hand2", command=self.root.iconify)
        min_btn.pack(side="left", padx=2)
        
        # Кнопка закрытия
        close_btn = tk.Button(controls_frame, text="✕", font=("Consolas", 14),
                             bg="black", fg="white",
                             activebackground="#330000", activeforeground="white",
                             relief="flat", width=3, height=1,
                             cursor="hand2", command=self.root.destroy)
        close_btn.pack(side="left", padx=2)
        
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
        self.create_binary_background(self.root, with_smile=False)
        
        # Фрейм для контента
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        self.current_frame = frame
        
        # Заголовок
        title = tk.Label(frame, text="◈ ДОСТУПНЫЕ ПРОГРАММЫ ◈", 
                        font=("Consolas", 32, "bold"),
                        fg="white", bg="black")
        title.pack(pady=20)
        
        # Список программ
        if not self.programs:
            no_prog = tk.Label(frame, text="Нет загруженных программ\nНажмите 'Загрузить программу'", 
                              font=("Consolas", 16),
                              fg="#666666", bg="black")
            no_prog.pack(pady=50)
        else:
            # Создаем скроллируемый список
            list_container = tk.Frame(frame, bg="black", padx=20, pady=20)
            list_container.pack(pady=20)
            
            # Заголовки колонок
            header_frame = tk.Frame(list_container, bg="#1a1a1a", padx=10, pady=5)
            header_frame.pack(fill="x", pady=(0, 5))
            
            tk.Label(header_frame, text="НАЗВАНИЕ", 
                    font=("Consolas", 12, "bold"),
                    fg="#888888", bg="#1a1a1a", width=25, anchor="w").pack(side="left", padx=5)
            tk.Label(header_frame, text="ТИП", 
                    font=("Consolas", 12, "bold"),
                    fg="#888888", bg="#1a1a1a", width=10, anchor="w").pack(side="left", padx=5)
            tk.Label(header_frame, text="ДОБАВЛЕНА", 
                    font=("Consolas", 12, "bold"),
                    fg="#888888", bg="#1a1a1a", width=20, anchor="w").pack(side="left", padx=5)
            
            # Список
            list_frame = tk.Frame(list_container, bg="black")
            list_frame.pack()
            
            scrollbar = tk.Scrollbar(list_frame, bg="#1a1a1a")
            scrollbar.pack(side="right", fill="y")
            
            listbox = tk.Listbox(list_frame, font=("Consolas", 13),
                                bg="#0a0a0a", fg="white",
                                selectbackground="white", selectforeground="black",
                                width=70, height=12,
                                yscrollcommand=scrollbar.set,
                                relief="flat", highlightthickness=0)
            listbox.pack(side="left")
            scrollbar.config(command=listbox.yview)
            
            # Заполняем список
            self.program_list_data = []
            for name, data in sorted(self.programs.items()):
                prog_type = data.get("type", "other")
                added = data.get("added", "Неизвестно")
                display_text = f"  {name:<30} {prog_type:<12} {added}"
                listbox.insert("end", display_text)
                self.program_list_data.append(name)
            
            # Кнопки действий
            btn_frame = tk.Frame(frame, bg="black")
            btn_frame.pack(pady=20)
            
            def run_selected():
                selection = listbox.curselection()
                if selection:
                    idx = selection[0]
                    name = self.program_list_data[idx]
                    self.run_program(name)
                else:
                    messagebox.showwarning("Внимание", "Выберите программу для запуска")
            
            run_btn = tk.Button(btn_frame, text="▶ ЗАПУСТИТЬ", 
                               font=("Consolas", 14, "bold"),
                               bg="white", fg="black",
                               activebackground="#cccccc", activeforeground="black",
                               relief="flat", width=15, height=1,
                               cursor="hand2", command=run_selected)
            run_btn.pack(side="left", padx=5)
            
            def delete_selected():
                selection = listbox.curselection()
                if selection:
                    idx = selection[0]
                    name = self.program_list_data[idx]
                    if messagebox.askyesno("Подтверждение", f"Удалить программу '{name}'?"):
                        del self.programs[name]
                        self.save_programs()
                        self.show_programs_list()
                else:
                    messagebox.showwarning("Внимание", "Выберите программу для удаления")
            
            delete_btn = tk.Button(btn_frame, text="🗑 УДАЛИТЬ", 
                                  font=("Consolas", 14),
                                  bg="#330000", fg="white",
                                  activebackground="#550000", activeforeground="white",
                                  relief="flat", width=15, height=1,
                                  cursor="hand2", command=delete_selected)
            delete_btn.pack(side="left", padx=5)
        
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
            
            if not os.path.exists(prog_path):
                messagebox.showerror("Ошибка", f"Файл не найден:\n{prog_path}")
                return
            
            try:
                if prog_type == "python":
                    subprocess.Popen([sys.executable, prog_path])
                elif prog_type == "executable":
                    subprocess.Popen([prog_path])
                else:
                    if sys.platform == "win32":
                        os.startfile(prog_path)
                    elif sys.platform == "darwin":
                        subprocess.Popen(["open", prog_path])
                    else:
                        subprocess.Popen(["xdg-open", prog_path])
                
                # Обновляем статистику
                self.programs[name]["last_run"] = time.strftime("%Y-%m-%d %H:%M:%S")
                runs = self.programs[name].get("run_count", 0)
                self.programs[name]["run_count"] = runs + 1
                self.save_programs()
                
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось запустить:\n{e}")
    
    def show_load_program(self):
        """Экран загрузки программы"""
        self.clear_screen()
        
        # Фон
        self.create_binary_background(self.root, with_smile=False)
        
        # Фрейм для контента
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        self.current_frame = frame
        
        # Заголовок
        title = tk.Label(frame, text="◈ ЗАГРУЗКА ПРОГРАММЫ ◈", 
                        font=("Consolas", 32, "bold"),
                        fg="white", bg="black")
        title.pack(pady=20)
        
        # Форма
        form_frame = tk.Frame(frame, bg="black", padx=50, pady=20)
        form_frame.pack(pady=20)
        
        # Поле имени
        tk.Label(form_frame, text="НАЗВАНИЕ ПРОГРАММЫ", 
                font=("Consolas", 12),
                fg="#888888", bg="black").pack(anchor="w", padx=5)
        
        name_entry = tk.Entry(form_frame, font=("Consolas", 16),
                             bg="#0a0a0a", fg="white",
                             insertbackground="white",
                             relief="solid", width=45,
                             highlightbackground="#333333",
                             highlightcolor="white",
                             highlightthickness=1)
        name_entry.pack(pady=5, ipady=5)
        
        # Поле пути
        tk.Label(form_frame, text="ПУТЬ К ФАЙЛУ", 
                font=("Consolas", 12),
                fg="#888888", bg="black").pack(anchor="w", padx=5, pady=(20, 0))
        
        path_frame = tk.Frame(form_frame, bg="black")
        path_frame.pack(pady=5)
        
        path_entry = tk.Entry(path_frame, font=("Consolas", 14),
                             bg="#0a0a0a", fg="white",
                             insertbackground="white",
                             relief="solid", width=40,
                             highlightbackground="#333333",
                             highlightcolor="white",
                             highlightthickness=1)
        path_entry.pack(side="left", ipady=5)
        
        def browse_file():
            filetypes = [
                ("Python файлы", "*.py"),
                ("Исполняемые файлы", "*.exe"),
                ("Все файлы", "*.*")
            ]
            path = filedialog.askopenfilename(filetypes=filetypes, title="Выберите программу")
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
        browse_btn.pack(pady=5, padx=10, side="left", ipady=3)
        
        # Описание
        tk.Label(form_frame, text="ОПИСАНИЕ (необязательно)", 
                font=("Consolas", 12),
                fg="#888888", bg="black").pack(anchor="w", padx=5, pady=(20, 0))
        
        desc_entry = tk.Entry(form_frame, font=("Consolas", 14),
                             bg="#0a0a0a", fg="white",
                             insertbackground="white",
                             relief="solid", width=45,
                             highlightbackground="#333333",
                             highlightcolor="white",
                             highlightthickness=1)
        desc_entry.pack(pady=5, ipady=5)
        
        # Статус
        status_label = tk.Label(frame, text="", 
                               font=("Consolas", 12),
                               fg="#33ff33", bg="black")
        status_label.pack(pady=10)
        
        # Кнопка загрузки
        def load_program():
            name = name_entry.get().strip()
            path = path_entry.get().strip()
            description = desc_entry.get().strip()
            
            if not name or not path:
                messagebox.showerror("Ошибка", "Заполните обязательные поля")
                return
            
            if not os.path.exists(path):
                messagebox.showerror("Ошибка", "Файл не найден")
                return
            
            if name in self.programs:
                if not messagebox.askyesno("Подтверждение", 
                    f"Программа '{name}' уже существует. Перезаписать?"):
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
                "description": description,
                "added": time.strftime("%Y-%m-%d %H:%M:%S"),
                "run_count": 0
            }
            self.save_programs()
            
            status_label.config(text=f"✓ Программа '{name}' успешно загружена!")
            self.root.after(1500, self.show_main_screen)
        
        load_btn = tk.Button(frame, text="⬆ ЗАГРУЗИТЬ", 
                            font=("Consolas", 16, "bold"),
                            bg="white", fg="black",
                            activebackground="#cccccc", activeforeground="black",
                            relief="flat", width=20, height=2,
                            cursor="hand2", command=load_program)
        load_btn.pack(pady=30)
        
        # Кнопка назад
        back_btn = tk.Button(frame, text="← НАЗАД", 
                            font=("Consolas", 14),
                            bg="#1a1a1a", fg="white",
                            activebackground="#333333", activeforeground="white",
                            relief="flat", width=15, height=1,
                            cursor="hand2", command=self.show_main_screen)
        back_btn.pack(pady=20)
        
        self.create_window_controls()
    
    def show_manage_programs(self):
        """Управление программами"""
        self.show_programs_list()
    
    def show_settings(self):
        """Настройки приложения"""
        self.clear_screen()
        
        # Фон
        self.create_binary_background(self.root, with_smile=False)
        
        # Фрейм для контента
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        self.current_frame = frame
        
        # Заголовок
        title = tk.Label(frame, text="◈ НАСТРОЙКИ ◈", 
                        font=("Consolas", 32, "bold"),
                        fg="white", bg="black")
        title.pack(pady=20)
        
        # Настройки
        settings_frame = tk.Frame(frame, bg="black", padx=50, pady=20)
        settings_frame.pack(pady=20)
        
        # Скорость анимации
        tk.Label(settings_frame, text="СКОРОСТЬ АНИМАЦИИ (мс)", 
                font=("Consolas", 12),
                fg="#888888", bg="black").pack(anchor="w", padx=5)
        
        speed_var = tk.StringVar(value=str(self.settings.get("animation_speed", 100)))
        speed_scale = tk.Scale(settings_frame, from_=50, to=500, 
                              orient="horizontal", variable=speed_var,
                              bg="black", fg="white", highlightthickness=0,
                              troughcolor="#333333", activebackground="white",
                              length=300)
        speed_scale.pack(pady=5)
        
        # Размер ячейки
        tk.Label(settings_frame, text="РАЗМЕР ЯЧЕЙКИ", 
                font=("Consolas", 12),
                fg="#888888", bg="black").pack(anchor="w", padx=5, pady=(20, 0))
        
        size_var = tk.StringVar(value=str(self.settings.get("cell_size", 20)))
        size_scale = tk.Scale(settings_frame, from_=10, to=40, 
                             orient="horizontal", variable=size_var,
                             bg="black", fg="white", highlightthickness=0,
                             troughcolor="#333333", activebackground="white",
                             length=300)
        size_scale.pack(pady=5)
        
        # Кнопка сохранения
        def save_settings():
            self.settings["animation_speed"] = int(speed_var.get())
            self.settings["cell_size"] = int(size_var.get())
            self.save_settings()
            messagebox.showinfo("Успех", "Настройки сохранены!")
        
        save_btn = tk.Button(frame, text="💾 СОХРАНИТЬ", 
                            font=("Consolas", 16, "bold"),
                            bg="white", fg="black",
                            activebackground="#cccccc", activeforeground="black",
                            relief="flat", width=20, height=2,
                            cursor="hand2", command=save_settings)
        save_btn.pack(pady=30)
        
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
        self.create_binary_background(self.root, with_smile=True)
        
        # Фрейм для контента
        frame = tk.Frame(self.root, bg="black")
        frame.place(relx=0.5, rely=0.7, anchor="center")
        self.current_frame = frame
        
        # Прощание
        goodbye = tk.Label(frame, text="До свидания", 
                          font=("Consolas", 48, "bold"),
                          fg="white", bg="black")
        goodbye.pack(pady=20)
        
        # Статистика сессии
        session_duration = int(time.time() - self.session_start)
        minutes = session_duration // 60
        seconds = session_duration % 60
        
        stats = tk.Label(frame, text=f"Длительность сессии: {minutes}м {seconds}с", 
                        font=("Consolas", 14),
                        fg="#666666", bg="black")
        stats.pack(pady=10)
        
        # Закрытие через 2.5 секунды
        self.root.after(2500, self.root.destroy)

# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    app = BinarySmileApp(root)
    root.mainloop()