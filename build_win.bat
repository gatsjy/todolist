@echo off
chcp 65001 > nul
title Todo List .exe 빌더

echo ========================================================
echo   🚀 Todo List Windows .exe 실행 파일 자동 생성기
echo ========================================================
echo.

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [오류] Python이 설치되어 있지 않거나 PATH에 등록되지 않았습니다.
    echo Python을 먼저 설치하고 다시 시도해 주세요.
    pause
    exit /b 1
)

echo [1/2] 필요한 의존성 확인 중...
python -m pip install -r requirements.txt

echo.
echo [2/2] PyInstaller를 사용하여 TodoListApp.exe 생성 중...
python build.py

echo.
echo 빌드가 완료되었습니다! 'dist' 폴더 안에 있는 TodoListApp.exe 파일만 복사하여 어디서든 실행할 수 있습니다.
pause
