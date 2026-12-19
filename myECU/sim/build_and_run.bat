@echo off
cd /d "%~dp0"

gcc -std=c99 -Wall -Wextra -pedantic -I. ^
    ..\src\BrakeSensor.c BrakeSensor_Sim.c ^
    -o BrakeSensor_Sim.exe

if errorlevel 1 (
    echo Compilation failed.
    exit /b 1
)

echo.
echo Running BrakeSensor simulation:
echo.
BrakeSensor_Sim.exe
