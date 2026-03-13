#!/usr/bin/env python3
"""
测试token估算功能
"""
import sys
import os

# 添加backend目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.api.chapters import _estimate_token_usage


def test_token_estimation():
    """测试token估算功能"""

    print("=== 测试token估算功能 ===")

    # 测试用例1：正常情况
    prompt = "这是一个测试提示词" * 10  # 约70字
    context = "这是上下文信息" * 20  # 约80字
    target_word_count = 1000

    result = _estimate_token_usage(prompt, context, target_word_count, "gpt-4")
    print(f"测试1 - 正常情况:")
    print(f"  输入token: {result['input_tokens']}")
    print(f"  输出token: {result['output_tokens']}")
    print(f"  总token: {result['total_tokens']}")
    print(f"  模型限制: {result['model_limit']}")
    print(f"  使用比例: {result['usage_percentage']:.1f}%")
    print(f"  剩余token: {result['remaining_tokens']}")

    # 测试用例2：大上下文情况
    prompt = "这是一个很长的提示词" * 100  # 约700字
    context = "这是很长的上下文信息" * 200  # 约1400字
    target_word_count = 3000

    result = _estimate_token_usage(prompt, context, target_word_count, "gpt-4")
    print(f"\n测试2 - 大上下文情况:")
    print(f"  输入token: {result['input_tokens']}")
    print(f"  输出token: {result['output_tokens']}")
    print(f"  总token: {result['total_tokens']}")
    print(f"  模型限制: {result['model_limit']}")
    print(f"  使用比例: {result['usage_percentage']:.1f}%")
    print(f"  剩余token: {result['remaining_tokens']}")

    # 测试用例3：不同模型
    models = ["gpt-4", "gpt-4-32k", "gpt-4o", "claude-3-opus", "gemini-pro"]
    print(f"\n测试3 - 不同模型限制:")
    for model in models:
        result = _estimate_token_usage(prompt, context, target_word_count, model)
        print(f"  {model}: 限制={result['model_limit']}, 使用={result['usage_percentage']:.1f}%")

    print("\n=== 测试完成 ===")


if __name__ == "__main__":
    test_token_estimation()