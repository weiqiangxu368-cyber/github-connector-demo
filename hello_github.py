"""
GitHub 连接器功能演示脚本
由 Manus 自动创建
"""

def greet(name: str) -> str:
    """返回问候语"""
    return f"Hello, {name}! GitHub 连接器测试成功 🎉"


def fibonacci(n: int) -> list:
    """生成斐波那契数列"""
    seq = [0, 1]
    for i in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


if __name__ == "__main__":
    print(greet("GitHub"))
    print("斐波那契数列(前10项):", fibonacci(10))
