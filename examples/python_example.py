"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Python 调用示例
官方网站: https://ahg.codes
Base URL: https://ahg.codes/v1
"""

from openai import OpenAI


def basic_chat():
    """基础对话示例"""
    client = OpenAI(
        api_key="YOUR_API_KEY",       # 替换为你的蓝鹰API Key
        base_url="https://ahg.codes/v1"  # 蓝鹰API地址
    )

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "你是一个有帮助的AI助手。"},
            {"role": "user", "content": "你好，请介绍一下蓝鹰AI网关的优势。"}
        ]
    )

    print("回复:", response.choices[0].message.content)
    print("消耗Token:", response.usage)


def streaming_chat():
    """流式响应示例"""
    client = OpenAI(
        api_key="YOUR_API_KEY",
        base_url="https://ahg.codes/v1"
    )

    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "用Python写一个快速排序算法"}
        ],
        stream=True
    )

    print("流式回复:", end=" ")
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


def claude_chat():
    """Claude模型调用示例"""
    client = OpenAI(
        api_key="YOUR_API_KEY",
        base_url="https://ahg.codes/v1"
    )

    response = client.chat.completions.create(
        model="claude-4-sonnet",
        messages=[
            {"role": "user", "content": "解释量子纠缠的基本原理"}
        ]
    )

    print("Claude回复:", response.choices[0].message.content)


def multi_turn_chat():
    """多轮对话示例"""
    client = OpenAI(
        api_key="YOUR_API_KEY",
        base_url="https://ahg.codes/v1"
    )

    messages = [
        {"role": "system", "content": "你是一个专业的Python编程导师。"}
    ]

    # 第一轮
    messages.append({"role": "user", "content": "什么是装饰器？"})
    response = client.chat.completions.create(model="gpt-4o", messages=messages)
    print("助手:", response.choices[0].message.content)
    messages.append(response.choices[0].message)

    # 第二轮
    messages.append({"role": "user", "content": "能给我一个实际的应用场景吗？"})
    response = client.chat.completions.create(model="gpt-4o", messages=messages)
    print("助手:", response.choices[0].message.content)


if __name__ == "__main__":
    print("=" * 50)
    print("蓝鹰AI网关 Python SDK 调用示例")
    print("官方网站: https://ahg.codes")
    print("=" * 50)
    print()

    # 运行前请替换 YOUR_API_KEY 为你的真实API Key
    # basic_chat()
    # streaming_chat()
    # claude_chat()
    # multi_turn_chat()

    print("请取消注释上方函数调用，并替换API Key后运行。")
    print("注册即送免费测试额度: https://ahg.codes")
