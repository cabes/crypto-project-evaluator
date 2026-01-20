@echo off
REM 代币经济学分析器 - Windows 启动脚本

setlocal enabledelayedexpansion

REM 检查 Docker 是否安装
docker --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker 未安装，请先安装 Docker Desktop
    exit /b 1
)

REM 创建必要的目录
if not exist "output" mkdir output
if not exist "data" mkdir data

REM 解析命令
set COMMAND=%1

if "%COMMAND%"=="" set COMMAND=help
if "%COMMAND%"=="help" goto :show_help
if "%COMMAND%"=="build" goto :build
if "%COMMAND%"=="run" goto :run
if "%COMMAND%"=="interactive" goto :interactive
if "%COMMAND%"=="batch" goto :batch
if "%COMMAND%"=="clean" goto :clean

echo [ERROR] 未知命令: %COMMAND%
goto :show_help

:build
echo [INFO] 构建 Docker 镜像...
docker build -t tokenomics-analyzer:1.0.0 .
if errorlevel 1 (
    echo [ERROR] 镜像构建失败
    exit /b 1
)
echo [INFO] 镜像构建完成！
goto :end

:run
call :build
echo [INFO] 运行单项目分析（示例模式）...
docker run --rm -v "%cd%\output:/app/output" tokenomics-analyzer:1.0.0
goto :end

:interactive
call :build
echo [INFO] 运行交互式分析...
docker run -it --rm -v "%cd%\output:/app/output" tokenomics-analyzer:1.0.0 python tokenomics_analyzer.py --interactive
goto :end

:batch
call :build
set JSON_FILE=%2
if "%JSON_FILE%"=="" set JSON_FILE=example_projects.json

if not exist "%JSON_FILE%" (
    echo [ERROR] 文件不存在: %JSON_FILE%
    exit /b 1
)

REM 复制文件到 data 目录
copy "%JSON_FILE%" "data\" >nul

echo [INFO] 运行批量分析: %JSON_FILE%
docker run --rm ^
    -v "%cd%\output:/app/output" ^
    -v "%cd%\data:/app/data:ro" ^
    tokenomics-analyzer:1.0.0 ^
    python batch_analyzer.py /app/data/%JSON_FILE%
goto :end

:clean
echo [INFO] 清理输出文件...
if exist "output\*" del /q "output\*"
echo [INFO] 清理完成！
goto :end

:show_help
echo 代币经济学分析器 - Docker 启动脚本 (Windows)
echo.
echo 用法: %~nx0 [命令] [参数]
echo.
echo 命令:
echo   build              构建 Docker 镜像
echo   run                运行单项目分析（示例模式）
echo   interactive        运行交互式分析
echo   batch [file]       运行批量分析（默认: example_projects.json）
echo   clean              清理输出文件
echo   help               显示此帮助信息
echo.
echo 示例:
echo   %~nx0 build                          # 构建镜像
echo   %~nx0 run                            # 运行示例分析
echo   %~nx0 interactive                    # 交互式输入
echo   %~nx0 batch my_projects.json         # 批量分析自定义文件
echo   %~nx0 clean                          # 清理输出
echo.
echo 输出文件位置: .\output\
echo.
echo 更多信息请查看 DOCKER.md
goto :end

:end
endlocal
