@echo off
REM Скрипт автозапуску бота для Windows
REM Запускає бота в фоновому режимі без вікна консолі

cd /d "%~dp0.."
start /B pythonw run.py

echo Bot started in background mode
