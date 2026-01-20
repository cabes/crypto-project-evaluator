@echo off
REM Windows batch script to run Crypto Project Evaluator in Docker

echo ================================================================================
echo Crypto Project Evaluator - Docker Runner (Windows)
echo ================================================================================

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Docker is not installed or not in PATH
    echo Please install Docker Desktop from https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

REM Check if docker-compose is installed
docker-compose --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: docker-compose is not installed
    echo Please install docker-compose
    pause
    exit /b 1
)

echo.
echo Building Docker image...
docker-compose build

if %errorlevel% neq 0 (
    echo ERROR: Failed to build Docker image
    pause
    exit /b 1
)

echo.
echo Running analysis...
docker-compose up tokenomics-analyzer

echo.
echo ================================================================================
echo Analysis complete! Check the output/ directory for results.
echo ================================================================================
pause
