@echo off
cd /d "%~dp0"
if not exist out mkdir out
dir /s /b src\*.java > sources.txt
javac -d out @sources.txt
if errorlevel 1 (
    del sources.txt
    echo ERROR de compilacion
    exit /b 1
)
del sources.txt
java -cp out lcg.Main