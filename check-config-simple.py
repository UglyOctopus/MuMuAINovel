#!/usr/bin/env python3
"""
MuMuAINovel 配置检查脚本 (简化版)
检查 Docker 配置和 .env 文件配置
"""

import os
import sys
import re

def check_env_file():
    """检查 .env 文件配置"""
    print("检查 .env 文件...")

    if not os.path.exists(".env"):
        print("错误: .env 文件不存在")
        return False

    with open(".env", "r", encoding="utf-8") as f:
        content = f.read()

    issues = []

    # 检查 OpenAI API 密钥
    if "OPENAI_API_KEY=your_openai_api_key_here" in content:
        issues.append("警告: OpenAI API 密钥未配置 (使用默认占位符)")

    # 检查必要的配置项
    required_configs = [
        "POSTGRES_PASSWORD",
        "APP_PORT",
        "APP_HOST",
        "DEBUG"
    ]

    for config in required_configs:
        if not re.search(f"^{config}=", content, re.MULTILINE):
            issues.append(f"警告: 缺少配置项: {config}")

    if issues:
        print("发现以下问题:")
        for issue in issues:
            print(f"  {issue}")
    else:
        print("OK: .env 文件配置正常")

    return len(issues) == 0

def check_docker_compose():
    """检查 docker-compose.yml 文件"""
    print("\n检查 docker-compose.yml 文件...")

    if not os.path.exists("docker-compose.yml"):
        print("错误: docker-compose.yml 文件不存在")
        return False

    try:
        with open("docker-compose.yml", "r", encoding="utf-8") as f:
            content = f.read()

        issues = []

        # 检查基本结构
        if "services:" not in content:
            issues.append("错误: 缺少 services 配置")

        if "postgres:" not in content:
            issues.append("错误: 缺少 postgres 服务")

        if "mumuainovel:" not in content:
            issues.append("错误: 缺少 mumuainovel 服务")

        if "networks:" not in content:
            issues.append("警告: 缺少 networks 配置")

        if "volumes:" not in content:
            issues.append("警告: 缺少 volumes 配置")

        if issues:
            print("发现以下问题:")
            for issue in issues:
                print(f"  {issue}")
        else:
            print("OK: docker-compose.yml 配置正常")

        return len(issues) == 0

    except Exception as e:
        print(f"错误: 检查 docker-compose.yml 时出错: {e}")
        return False

def check_dockerfile():
    """检查 Dockerfile 文件"""
    print("\n检查 Dockerfile 文件...")

    if not os.path.exists("Dockerfile"):
        print("错误: Dockerfile 文件不存在")
        return False

    try:
        with open("Dockerfile", "r", encoding="utf-8") as f:
            content = f.read()

        issues = []

        # 检查必要的指令
        required_instructions = [
            "FROM",
            "WORKDIR",
            "COPY",
            "RUN",
            "EXPOSE",
            "ENTRYPOINT"
        ]

        for instruction in required_instructions:
            if instruction not in content:
                issues.append(f"警告: 缺少 {instruction} 指令")

        if issues:
            print("发现以下问题:")
            for issue in issues:
                print(f"  {issue}")
        else:
            print("OK: Dockerfile 配置正常")

        return len(issues) == 0

    except Exception as e:
        print(f"错误: 检查 Dockerfile 时出错: {e}")
        return False

def main():
    """主函数"""
    print("=" * 48)
    print("MuMuAINovel Docker 配置检查")
    print("=" * 48)

    all_ok = True

    # 检查各项配置
    if not check_env_file():
        all_ok = False

    if not check_docker_compose():
        all_ok = False

    if not check_dockerfile():
        all_ok = False

    print("\n" + "=" * 48)
    if all_ok:
        print("所有配置检查通过!")
        print("可以运行 start-docker.bat 启动服务")
    else:
        print("发现配置问题，请根据上述提示修复")
        print("修复后重新运行此脚本检查")
    print("=" * 48)

    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())