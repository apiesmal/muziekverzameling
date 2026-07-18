@echo off
chcp 65001 >nul
title Muziekverzameling bijwerken
echo ============================================================
echo   Wijzigingen uploaden naar GitHub
echo ============================================================
echo.
where git >nul 2>nul
if errorlevel 1 (
    echo [X] Git niet gevonden. Zie PUBLICEREN.md, stap 1.
    pause
    exit /b
)
cd /d "%~dp0"
git add -A
git commit -m "Verzameling bijgewerkt"
git push
echo.
if errorlevel 1 (
    echo [!] Er ging iets mis. Heb je stap 3 (eerste upload) al gedaan?
) else (
    echo [OK] Bijgewerkt! De website is binnen een minuut vernieuwd.
)
echo.
pause
