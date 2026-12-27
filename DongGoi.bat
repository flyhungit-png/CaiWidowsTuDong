@echo off
cd /d "%~dp0"
py -3 -m pip install --upgrade pyinstaller || goto loi
py -3 -m PyInstaller --clean --noconfirm --onefile --noconsole --uac-admin --icon=logo3.ico --name CaiWin caiwin.py || goto loi
echo.
echo Xong. File nam tai: %~dp0dist\CaiWin.exe
pause
exit /b
:loi
echo Dong goi bi loi. Chup man hinh nay lai.
pause
