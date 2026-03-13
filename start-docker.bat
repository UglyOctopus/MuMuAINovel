@echo off
REM MuMuAINovel Docker 启动脚本 (Windows)

echo ================================================
echo 🚀 MuMuAINovel Docker 启动脚本
echo ================================================

REM 检查 Docker 是否运行
docker info > nul 2>&1
if errorlevel 1 (
    echo ❌ Docker 未运行，请启动 Docker Desktop
    pause
    exit /b 1
)

echo ✅ Docker 正在运行

REM 检查 .env 文件
if not exist ".env" (
    echo ❌ 错误: .env 文件不存在
    echo 请确保 .env 文件已创建并配置
    pause
    exit /b 1
)

echo ✅ .env 文件存在

REM 检查 OpenAI API 密钥配置
findstr /C:"OPENAI_API_KEY=your_openai_api_key_here" .env > nul
if not errorlevel 1 (
    echo ⚠️  警告: OpenAI API 密钥未配置
    echo 请在 .env 文件中设置 OPENAI_API_KEY
    set /p continue=是否继续? (y/n):
    if /i not "%continue%"=="y" (
        exit /b 1
    )
) else (
    echo ✅ OpenAI API 密钥已配置
)

REM 停止现有容器
echo 🛑 停止现有容器...
docker-compose down 2>nul

REM 构建并启动容器
echo 🔨 构建并启动容器...
docker-compose up --build -d

echo ⏳ 等待服务启动...
timeout /t 10 /nobreak > nul

REM 检查服务状态
echo 🔍 检查服务状态...
docker-compose ps | findstr "Up" > nul
if not errorlevel 1 (
    echo ✅ 服务已启动

    REM 获取应用访问地址
    for /f "tokens=2 delims==" %%i in ('findstr "^APP_PORT=" .env') do set APP_PORT=%%i
    if "%APP_PORT%"=="" set APP_PORT=8000

    echo.
    echo ================================================
    echo 🎉 MuMuAINovel 已成功启动!
    echo ================================================
    echo 🌐 访问地址: http://localhost:%APP_PORT%
    echo 🔑 默认登录账号:
    echo    用户名: admin
    echo    密码: admin123
    echo.
    echo 📊 查看日志: docker-compose logs -f
    echo 🛑 停止服务: docker-compose down
    echo ================================================
) else (
    echo ❌ 服务启动失败
    echo 查看详细日志: docker-compose logs
    pause
    exit /b 1
)

pause