@echo off
REM Скрипт автозапуску адмін-панелі для Windows

cd /d "%~dp0.."
start /B pythonw scripts\admin_panel.py

echo Admin panel started in background mode
