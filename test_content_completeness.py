#!/usr/bin/env python3
"""
测试内容完整性检查功能
"""

import sys
import os

# 添加backend目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.api.chapters import _check_content_completeness


def test_content_completeness():
    """测试内容完整性检查"""

    print("=== 测试内容完整性检查 ===")

    # 测试用例1：正常内容
    normal_content = "这是一个完整的章节内容。" * 100  # 约800字
    result = _check_content_completeness(normal_content, 1000, 500)
    print(f"测试1 - 正常内容 (800字): {'通过' if result else '失败'}")

    # 测试用例2：过短内容
    short_content = "这是一个很短的章节。" * 10  # 约80字
    result = _check_content_completeness(short_content, 1000, 500)
    print(f"测试2 - 过短内容 (80字): {'通过' if not result else '失败'} (期望: 失败)")

    # 测试用例3：达到目标80%但结尾不完整
    incomplete_content = "这是一个章节内容" * 80  # 约640字，没有句号结尾
    result = _check_content_completeness(incomplete_content, 800, 400)
    print(f"测试3 - 无标点结尾 (640字): {'通过' if not result else '失败'} (期望: 可能失败)")

    # 测试用例4：包含截断标记
    truncated_content = "这是一个章节内容" * 50 + "……未完待续"
    result = _check_content_completeness(truncated_content, 1000, 500)
    print(f"测试4 - 包含截断标记: {'通过' if not result else '失败'} (期望: 失败)")

    # 测试用例5：空内容
    empty_content = ""
    result = _check_content_completeness(empty_content, 1000, 500)
    print(f"测试5 - 空内容: {'通过' if not result else '失败'} (期望: 失败)")

    # 测试用例6：刚好达到最小字数
    min_content = "测试内容" * 63  # 约500字
    result = _check_content_completeness(min_content, 1000, 500)
    print(f"测试6 - 刚好最小字数 (500字): {'通过' if result else '失败'} (期望: 通过)")

    print("\n=== 测试完成 ===")


if __name__ == "__main__":
    test_content_completeness()