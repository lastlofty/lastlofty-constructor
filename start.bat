@echo off
chcp 65001 >nul
title Lastlofty Constructor
echo ╔═══════════════════════════════════════╗
echo ║   Lastlofty Constructor v2.0          ║
echo ║   Запуск приложения...                ║
echo ╚═══════════════════════════════════════╝
echo.
python lastlofty_constructor_pro.py
if errorlevel 1 (
    echo.
    echo [ОШИБКА] Не удалось запустить приложение
    echo Убедитесь, что Python установлен и добавлен в PATH
    pause
)
