# Lastlofty Constructor PRO

🇷🇺 [Русский](#-русский) · 🇬🇧 [English](#-english)

---

## 🇷🇺 Русский

Персональная библиотека программ и инструментов с уникальным бинарным дизайном.

![Версия](https://img.shields.io/badge/версия-2.0-white)
![Python](https://img.shields.io/badge/python-3.7+-white)
![Лицензия](https://img.shields.io/badge/лицензия-MIT-white)

## Особенности

- **Полноэкранный режим без рамок** (1920x1080)
- **Анимированная бинарная улыбка** - улыбка театральной маски "Комедия", состоящая из единиц и нулей, которые постоянно меняются
- **Система входа** - защищенный доступ
- **Управление программами** - загрузка, запуск, удаление программ из единого интерфейса
- **Настройки** - настройка скорости анимации и размера ячеек
- **Черно-белый минималистичный дизайн**
- **Статистика** - отслеживание использования программ

## Данные для входа

- **Пользователь:** `Lastlofty`
- **Пароль:** `!Lastlofty!_asgart`

## Скриншоты интерфейса

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  01010101  10101010  01010101                                          − ✕  ║
║                                                                              ║
║                                                                              ║
║                                                                              ║
║                         11111111    11111111                                 ║
║                         11111111    11111111          ◈ УЛЫБКА ИЗ БИНАРНОГО  ║
║                         11111111    11111111            КОДА (АНИМИРОВАННАЯ) ║
║                                                                              ║
║                              11111111                                        ║
║                                                                              ║
║                    1111111111111111111111111111                              ║
║                   111111111111111111111111111111                             ║
║                    1111111111111111111111111111                              ║
║                                                                              ║
║                                                                              ║
║                                                                              ║
║                                                                              ║
║                                                                              ║
║                                                                              ║
║                                                                              ║
║                                                                              ║
║                        Приветствую, Lastlofty                                ║
║                                                                              ║
║                     Загружено программ: 4 | Сессия: 14:32                    ║
║                                                                              ║
║                    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                          ║
║                                                                              ║
║                      ▶  ИСПОЛЬЗОВАТЬ ПРОГРАММУ                               ║
║                      ⬆  ЗАГРУЗИТЬ ПРОГРАММУ                                  ║
║                      ⚙  УПРАВЛЕНИЕ ПРОГРАММАМИ                               ║
║                      ◈  НАСТРОЙКИ                                            ║
║                      ⏻  ВЫХОД                                                ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

## Функционал

### Главный экран
После входа вы увидите:
- Анимированную бинарную улыбку на черном фоне
- Приветствие "Приветствую, Lastlofty"
- Информацию о количестве программ и времени сессии
- Меню с пятью кнопками

### Кнопки меню

1. **▶ Использовать программу** - открывает список всех загруженных программ для запуска
2. **⬆ Загрузить программу** - позволяет добавить новую программу в библиотеку
3. **⚙ Управление программами** - управление загруженными программами (запуск, удаление)
4. **◈ Настройки** - настройка скорости анимации и размера ячеек бинарного кода
5. **⏻ Выход** - завершает работу приложения с надписью "До свидания"

### Поддерживаемые типы файлов

- **Python скрипты** (.py) - запускаются через интерпретатор Python
- **Исполняемые файлы** (.exe) - запускаются напрямую
- **Любые другие файлы** - открываются системным приложением по умолчанию

### Управление окном

- **✕** - закрыть приложение
- **−** - свернуть окно
- **Перетаскивание** - окно можно перемещать, удерживая верхнюю часть

## Встроенные утилиты

В комплект входят готовые утилиты, которые можно сразу загрузить в конструктор:

### 1. Text Cipher (`text_cipher.py`)
Шифратор текста с поддержкой:
- Шифра Цезаря (сдвиг на N позиций)
- XOR шифрование (с произвольным ключом)
- Загрузка и сохранение файлов

**Использование:** Загрузите файл → выберите метод → введите ключ → зашифруйте/расшифруйте

### 2. File Converter (`file_converter.py`)
Конвертер данных между форматами:
- Текст ↔ Base64
- Текст ↔ HEX
- Текст ↔ Binary

**Использование:** Введите текст → выберите направление конвертации → конвертируйте

### 3. Simple Editor (`example_program.py`)
Простой текстовый редактор с:
- Созданием, открытием, сохранением файлов
- Темной темой оформления
- Поддержкой кодировки UTF-8

### 4. Password Generator (`password_generator.py`)
Генератор паролей с настройками:
- Длина пароля (8-64 символа)
- Использование заглавных/строчных букв
- Использование цифр и спецсимволов
- Копирование в буфер обмена

## Установка и запуск

### Требования
- Python 3.7 или выше
- tkinter (обычно включен в стандартную поставку Python)

### Быстрый запуск

**Windows:**
```batch
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

**Или напрямую через Python:**
```bash
python lastlofty_constructor_pro.py
```

### Ручная установка

1. Скачайте все файлы в одну папку
2. Убедитесь, что Python установлен:
   ```bash
   python --version
   ```
3. Запустите приложение:
   ```bash
   python lastlofty_constructor_pro.py
   ```

## Файлы проекта

```
lastlofty-constructor/
├── lastlofty_constructor_pro.py    # Основное приложение (PRO версия)
├── lastlofty_constructor.py        # Базовая версия
├── start.bat                       # Скрипт запуска для Windows
├── start.sh                        # Скрипт запуска для Linux/Mac
├── requirements.txt                # Зависимости (не требуются)
├── README.md                       # Этот файл
│
├── text_cipher.py                  # Шифратор текста
├── file_converter.py               # Конвертер файлов
├── example_program.py              # Текстовый редактор
├── password_generator.py           # Генератор паролей
│
├── programs.json                   # База данных программ (создается автоматически)
└── settings.json                   # Настройки приложения (создается автоматически)
```

## Настройки

В разделе "Настройки" можно изменить:

- **Скорость анимации** (50-500 мс) - чем меньше значение, тем быстрее меняются цифры
- **Размер ячейки** (10-40 пикселей) - размер единиц и нулей в улыбке

## Добавление своих программ

1. Нажмите **"Загрузить программу"**
2. Введите название программы
3. Выберите файл через кнопку "Обзор..."
4. (Опционально) Добавьте описание
5. Нажмите **"Загрузить"**

Программа появится в списке доступных и будет готова к запуску.

## Безопасность

- Пароль хранится в коде (для однопользовательского режима)
- Данные программ сохраняются локально в `programs.json`
- Никакие данные не отправляются в интернет

## Кастомизация

### Изменение цветовой схемы

Откройте `lastlofty_constructor_pro.py` и найдите строки с цветами:

```python
bg="black"        # Фон
fg="white"        # Текст
bg="#1a1a1a"      # Темно-серый
bg="#0a0a0a"      # Очень темный
fg="#33ff33"      # Зеленый (для результатов)
```

### Изменение формы улыбки

В методе `create_binary_background()` можно изменить:
- Положение глаз (`dx, dy`)
- Размер улыбки (`r`)
- Форму дуги (коэффициенты в формуле)

## Лицензия

MIT License - свободное использование и модификация.

## Автор

**Lastlofty**

---

*"В мире единиц и нулей найди свою улыбку"*

---

## 🇬🇧 English

A personal launcher and toolbox with a distinctive **binary-code** UI, built in
Python + Tkinter. Add any program (`.py`, `.exe` or any file) to a single
library and launch it from one borderless full-screen interface featuring an
animated "binary smile", usage statistics and a login screen.

### Features

- 🖥 Borderless full-screen UI (1920×1080) with an animated binary-code smile
- 🔐 Login screen (single-user mode, credentials stored in code)
- 📚 Program library — add, launch and remove programs from one place
- ⚙️ Settings — animation speed and binary cell size
- 📊 Usage statistics (run counts, last run) saved in `programs.json`
- ⚫ Minimalist black-and-white design; nothing is sent to the internet

### Bundled utilities

| Tool | Description |
| --- | --- |
| `text_cipher.py` | Text encryption — Caesar shift and XOR with a custom key |
| `file_converter.py` | Convert text ↔ Base64 / HEX / Binary |
| `example_program.py` | Simple dark-themed UTF-8 text editor |
| `password_generator.py` | Configurable password generator with clipboard copy |

### Requirements

Python 3.7+ with `tkinter` (bundled with most Python installs). No extra
dependencies.

### Run

```bash
# Windows
start.bat

# Linux / macOS
chmod +x start.sh && ./start.sh

# or directly
python lastlofty_constructor_pro.py
```

### Project files

- `lastlofty_constructor_pro.py` — main application (PRO version)
- `lastlofty_constructor.py` — base version
- `text_cipher.py`, `file_converter.py`, `example_program.py`,
  `password_generator.py` — bundled utilities
- `start.bat` / `start.sh` — launch scripts
- `programs.json`, `settings.json` — created automatically at runtime

### License

MIT — free to use and modify. Author: **Lastlofty**.

*"In a world of ones and zeros, find your smile."*
