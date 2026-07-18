@echo off
chcp 65001 >nul
title Muziekverzameling naar GitHub uploaden

echo ============================================================
echo   Muziekverzameling uploaden naar GitHub
echo ============================================================
echo.

where git >nul 2>nul
if errorlevel 1 (
    echo [X] Git is niet gevonden op deze computer.
    echo.
    echo     Installeer Git eerst via: https://git-scm.com/download/win
    echo     Klik op alles "Next" tijdens de installatie, herstart daarna
    echo     deze computer en probeer dit script opnieuw.
    echo.
    pause
    exit /b
)
echo [OK] Git gevonden.
echo.

REM --- git identiteit instellen als die nog niet bestaat ---
git config user.name >nul 2>nul
if not errorlevel 1 goto has_identity
echo Git weet nog niet wie je bent. Dit hoeft maar een keer.
echo.
set /p GITNAME="Je naam (bijv. Martijn): "
set /p GITMAIL="Je e-mailadres: "
git config --global user.name "%GITNAME%"
git config --global user.email "%GITMAIL%"
echo.
echo [OK] Identiteit ingesteld.
echo.
:has_identity

echo Plak hieronder de URL van je (lege) GitHub-repository.
echo Voorbeeld: https://github.com/jouwnaam/muziekverzameling.git
echo.
set /p REPOURL="Repository-URL: "
if "%REPOURL%"=="" (
    echo.
    echo [X] Geen URL ingevuld. Gestopt.
    pause
    exit /b
)

echo.
echo ------------------------------------------------------------
echo  Bezig met uploaden... dit kan even duren (151 MB).
echo ------------------------------------------------------------
echo.

cd /d "%~dp0"

git init
git add -A
git commit -m "Muziekverzameling: 3400 albums met hoezen"
git branch -M main
git remote remove origin 2>nul
git remote add origin %REPOURL%
git push -u origin main

echo.
if errorlevel 1 (
    echo ------------------------------------------------------------
    echo  [!] Er ging iets mis bij het uploaden.
    echo      Meestal komt dit doordat je nog moet inloggen bij GitHub.
    echo      Er kan een venster zijn geopend om in te loggen - doe dat
    echo      en draai dit script daarna opnieuw.
    echo ------------------------------------------------------------
) else (
    echo ============================================================
    echo  [OK] Klaar! Alles is geupload.
    echo.
    echo  Ga nu naar je repository op github.com:
    echo    Settings  ^>  Pages  ^>  Branch: main  ^>  Save
    echo  Na een minuutje krijg je daar je telefoon-link.
    echo ============================================================
)
echo.
pause
