#!/usr/bin/env python3
"""
MuMuAINovel Configuration Check Script
Check Docker configuration and .env file
"""

import os
import sys
import re

def check_env_file():
    """Check .env file configuration"""
    print("Checking .env file...")

    if not os.path.exists(".env"):
        print("ERROR: .env file does not exist")
        return False

    with open(".env", "r", encoding="utf-8") as f:
        content = f.read()

    issues = []

    # Check OpenAI API key
    if "OPENAI_API_KEY=your_openai_api_key_here" in content:
        issues.append("WARNING: OpenAI API key not configured (using default placeholder)")

    # Check required configurations
    required_configs = [
        "POSTGRES_PASSWORD",
        "APP_PORT",
        "APP_HOST",
        "DEBUG"
    ]

    for config in required_configs:
        if not re.search(f"^{config}=", content, re.MULTILINE):
            issues.append(f"WARNING: Missing configuration: {config}")

    if issues:
        print("Found issues:")
        for issue in issues:
            print(f"  {issue}")
    else:
        print("OK: .env file configuration is valid")

    return len(issues) == 0

def check_docker_compose():
    """Check docker-compose.yml file"""
    print("\nChecking docker-compose.yml file...")

    if not os.path.exists("docker-compose.yml"):
        print("ERROR: docker-compose.yml file does not exist")
        return False

    try:
        with open("docker-compose.yml", "r", encoding="utf-8") as f:
            content = f.read()

        issues = []

        # Check basic structure
        if "services:" not in content:
            issues.append("ERROR: Missing services configuration")

        if "postgres:" not in content:
            issues.append("ERROR: Missing postgres service")

        if "mumuainovel:" not in content:
            issues.append("ERROR: Missing mumuainovel service")

        if "networks:" not in content:
            issues.append("WARNING: Missing networks configuration")

        if "volumes:" not in content:
            issues.append("WARNING: Missing volumes configuration")

        if issues:
            print("Found issues:")
            for issue in issues:
                print(f"  {issue}")
        else:
            print("OK: docker-compose.yml configuration is valid")

        return len(issues) == 0

    except Exception as e:
        print(f"ERROR: Error checking docker-compose.yml: {e}")
        return False

def check_dockerfile():
    """Check Dockerfile file"""
    print("\nChecking Dockerfile file...")

    if not os.path.exists("Dockerfile"):
        print("ERROR: Dockerfile file does not exist")
        return False

    try:
        with open("Dockerfile", "r", encoding="utf-8") as f:
            content = f.read()

        issues = []

        # Check required instructions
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
                issues.append(f"WARNING: Missing {instruction} instruction")

        if issues:
            print("Found issues:")
            for issue in issues:
                print(f"  {issue}")
        else:
            print("OK: Dockerfile configuration is valid")

        return len(issues) == 0

    except Exception as e:
        print(f"ERROR: Error checking Dockerfile: {e}")
        return False

def main():
    """Main function"""
    print("=" * 48)
    print("MuMuAINovel Docker Configuration Check")
    print("=" * 48)

    all_ok = True

    # Check all configurations
    if not check_env_file():
        all_ok = False

    if not check_docker_compose():
        all_ok = False

    if not check_dockerfile():
        all_ok = False

    print("\n" + "=" * 48)
    if all_ok:
        print("All configuration checks passed!")
        print("You can run start-docker.bat to start the service")
    else:
        print("Found configuration issues, please fix according to the prompts above")
        print("Run this script again after fixing the issues")
    print("=" * 48)

    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())