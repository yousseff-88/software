@echo off
setlocal
cd /d "%~dp0"
where docker >nul 2>&1
if errorlevel 1 goto missing
docker info >nul 2>&1
if errorlevel 1 goto missing
if not exist "out" mkdir out
set "EDUPROJECT=edutrackcheck%RANDOM%%RANDOM%"
set "OPENAI_API_KEY="
echo This local check needs port 5000. Stop EduTrack with Ctrl+C first.
docker compose -p "%EDUPROJECT%" config --quiet
if errorlevel 1 goto error
docker compose -p "%EDUPROJECT%" up --build -d --wait --wait-timeout 120
if errorlevel 1 goto error
docker compose -p "%EDUPROJECT%" ps > out\docker-check.txt
curl.exe -fsS http://127.0.0.1:5000/health >> out\docker-check.txt
if errorlevel 1 goto error
type out\docker-check.txt
docker compose -p "%EDUPROJECT%" logs --tail 10 web >> out\docker-check.txt
echo.
echo Check complete. See out\docker-check.txt.
docker compose -p "%EDUPROJECT%" down
pause
exit /b 0
:missing
echo Open Docker Desktop first. If it is missing, see START_HERE.txt.
pause
exit /b 1
:error
echo The Docker check did not finish. Check the output and port 5000.
docker compose -p "%EDUPROJECT%" down
pause
exit /b 1
