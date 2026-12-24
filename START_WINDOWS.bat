@echo off
setlocal
cd /d "%~dp0"
python -c "import sys; sys.exit(sys.version_info < (3,12))" >nul 2>&1
if errorlevel 1 goto trylauncher
python start_local.py 
if errorlevel 1 goto failed
goto finished
:trylauncher
py -3 start_local.py 
if errorlevel 1 goto failed
:finished
echo EduTrack stopped.
exit /b 0
:failed
echo Check the messages above and out\setup.txt, if present.
pause
exit /b 1
