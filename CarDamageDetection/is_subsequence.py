from typing import Iterable


def is_subsequence(s: str, t: str) -> bool:
    """判断字符串 s 是否为字符串 t 的子序列。

    子序列定义：从原字符串中删除若干（可以为 0）字符，且不改变剩余字符相对顺序而得到的新字符串。

    例子：
    - is_subsequence("ace", "abcde") -> True
    - is_subsequence("aec", "abcde") -> False

    时间复杂度：O(len(t))
    空间复杂度：O(1)
    """
    if not s:
        return True
    if not t:
        return False

    s_index: int = 0
    s_len: int = len(s)

    for ch in t:
        if ch == s[s_index]:
            s_index += 1
            if s_index == s_len:
                return True
    return False


def _run_cli(args: Iterable[str]) -> None:
    """简单的命令行接口。

    用法：
    - 交互式输入：直接运行脚本后根据提示输入 s 和 t
    - 命令行参数：python is_subsequence.py <s> <t>
    """
    import sys

    argv = list(args)
    if len(argv) >= 3:
        s, t = argv[1], argv[2]
    else:
        s = input("请输入字符串 s：").strip()
        t = input("请输入字符串 t：").strip()

    result = is_subsequence(s, t)
    print("True" if result else "False")


if __name__ == "__main__":
    import sys

    _run_cli(sys.argv)


