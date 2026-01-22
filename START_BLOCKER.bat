@echo off
echo ================================================
echo        TRADING BLOCKER LAUNCHER
echo ================================================
echo.
echo Select version to run:
echo.
echo 1. Standard Blocker (Normal mode)
echo 2. Advanced Blocker (Run as Admin - RECOMMENDED)
echo 3. Setup System Integration
echo 4. Edit Checklist Configuration
echo 5. Exit
echo.
set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    echo.
    echo Launching Standard Blocker...
    python trade_blocker.py
) else if "%choice%"=="2" (
    echo.
    echo Launching Advanced Blocker as Administrator...
    echo Right-click permission prompt will appear - click YES
    powershell -Command "Start-Process python -ArgumentList 'advanced_trade_blocker.py' -Verb RunAs"
) else if "%choice%"=="3" (
    echo.
    echo Launching System Integration Setup...
    python system_integration.py
) else if "%choice%"=="4" (
    echo.
    echo Opening checklist configuration file...
    if exist checklist_config.json (
        notepad checklist_config.json
    ) else (
        echo Configuration file not found. Run the blocker first to create it.
        pause
    )
) else if "%choice%"=="5" (
    echo.
    echo Goodbye!
    exit
) else (
    echo.
    echo Invalid choice. Please run again and select 1-5.
    pause
)

echo.
pause
