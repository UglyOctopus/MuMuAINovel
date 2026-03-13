#!/bin/bash
# MuMuAINovel Docker 启动脚本

set -e

echo "================================================"
echo "🚀 MuMuAINovel Docker 启动脚本"
echo "================================================"

# 检查 Docker 是否运行
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker 未运行，请启动 Docker Desktop"
    exit 1
fi

echo "✅ Docker 正在运行"

# 检查 .env 文件
if [ ! -f ".env" ]; then
    echo "❌ 错误: .env 文件不存在"
    echo "请确保 .env 文件已创建并配置"
    exit 1
fi

echo "✅ .env 文件存在"

# 检查 OpenAI API 密钥配置
if grep -q "OPENAI_API_KEY=your_openai_api_key_here" .env; then
    echo "⚠️  警告: OpenAI API 密钥未配置"
    echo "请在 .env 文件中设置 OPENAI_API_KEY"
    read -p "是否继续? (y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo "✅ OpenAI API 密钥已配置"
fi

# 停止现有容器
echo "🛑 停止现有容器..."
docker-compose down 2>/dev/null || true

# 构建并启动容器
echo "🔨 构建并启动容器..."
docker-compose up --build -d

echo "⏳ 等待服务启动..."
sleep 10

# 检查服务状态
echo "🔍 检查服务状态..."
if docker-compose ps | grep -q "Up"; then
    echo "✅ 服务已启动"

    # 获取应用访问地址
    APP_PORT=$(grep "^APP_PORT=" .env | cut -d'=' -f2)
    APP_PORT=${APP_PORT:-8000}

    echo ""
    echo "================================================"
    echo "🎉 MuMuAINovel 已成功启动!"
    echo "================================================"
    echo "🌐 访问地址: http://localhost:${APP_PORT}"
    echo "🔑 默认登录账号:"
    echo "   用户名: admin"
    echo "   密码: admin123"
    echo ""
    echo "📊 查看日志: docker-compose logs -f"
    echo "🛑 停止服务: docker-compose down"
    echo "================================================"
else
    echo "❌ 服务启动失败"
    echo "查看详细日志: docker-compose logs"
    exit 1
fi