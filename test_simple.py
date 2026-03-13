#!/usr/bin/env python3
"""
简单测试内容完整性检查逻辑
"""

def _check_content_completeness(content: str, target_word_count: int, min_acceptable_words: int) -> bool:
    """
    检查章节内容是否完整

    Args:
        content: 生成的章节内容
        target_word_count: 目标字数
        min_acceptable_words: 最小可接受字数

    Returns:
        bool: 内容是否完整
    """
    if not content or len(content.strip()) == 0:
        return False

    actual_word_count = len(content)

    # 1. 检查是否达到最小可接受字数
    if actual_word_count < min_acceptable_words:
        print(f"[ERROR] 内容过短: {actual_word_count}字 < 最小要求{min_acceptable_words}字")
        return False

    # 2. 检查是否达到目标字数的80%
    if actual_word_count < int(target_word_count * 0.8):
        print(f"[ERROR] 内容不足: {actual_word_count}字 < 目标80%({int(target_word_count * 0.8)}字)")
        return False

    # 3. 检查内容是否以完整句子结束（简单检查）
    # 移除末尾空白字符
    trimmed_content = content.strip()
    if trimmed_content:
        # 检查是否以常见标点结尾（句号、问号、感叹号、省略号）
        last_char = trimmed_content[-1]
        if last_char not in ['。', '！', '？', '…', '.', '!', '?']:
            # 如果不是标点结尾，检查最后一段是否完整
            paragraphs = trimmed_content.split('\n')
            if paragraphs:
                last_paragraph = paragraphs[-1].strip()
                if len(last_paragraph) < 20:  # 最后一段太短可能不完整
                    print(f"[WARN] 内容可能不完整: 最后一段只有{len(last_paragraph)}字")
                    return False

    # 4. 检查内容是否包含明显的截断标记
    truncation_indicators = ['...', '……', '未完待续', '待续', '（未完）', '(未完)']
    for indicator in truncation_indicators:
        if indicator in trimmed_content[-50:]:  # 检查最后50个字符
            print(f"[WARN] 内容包含截断标记: {indicator}")
            return False

    print(f"[OK] 内容完整性检查通过: {actual_word_count}字 (目标{target_word_count}字)")
    return True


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
    min_content = "测试内容" * 125  # 约500字
    result = _check_content_completeness(min_content, 1000, 500)
    print(f"测试6 - 刚好最小字数 (500字): {'通过' if result else '失败'} (期望: 通过)")

    print("\n=== 测试完成 ===")


if __name__ == "__main__":
    test_content_completeness()