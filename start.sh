#!/bin/bash
# Lastlofty Constructor v2.0
# Скрипт запуска для Linux/Mac

echo "╔═══════════════════════════════════════╗"
echo "║   Lastlofty Constructor v2.0          ║"
echo "║   Запуск приложения...                ║"
echo "╚═══════════════════════════════════════╝"
echo ""

# Проверка наличия Python
if ! command -v python3 &> /dev/null; then
    echo "[ОШИБКА] Python3 не найден"
    echo "Пожалуйста, установите Python 3.7 или выше"
    exit 1
fi

# Запуск приложения
python3 lastlofty_constructor_pro.py

if [ $? -ne 0 ]; then
    echo ""
    echo "[ОШИБКА] Не удалось запустить приложение"
    read -p "Нажмите Enter для выхода..."
fi
