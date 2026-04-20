import dashscope
from dashscope import Generation

  # ===== 填入你的 API Key =====
dashscope.api_key = "sk-ffc6323a1dc04f0ea7a161d03178bc12"


  # ===== 调用 AI =====
def ask_ai(prompt):
    response = Generation.call(
        model="qwen-plus",
        messages=[{"role": "user", "content": prompt}]
    )
    if response.status_code == 200:
        return response.output.text
    else:
        return f"调用失败：{response.message}"


  # ===== 测试一下 =====
if __name__ == "__main__":
    result = ask_ai("你好，请介绍一下你自己")
    print(result)