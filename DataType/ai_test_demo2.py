from zhipuai import ZhipuAI

  # ===== 填入你的 API Key =====
client = ZhipuAI(api_key="8daa65d1f4bc426592bc12e7dd6813cf.4MO4h9sG2BflGh9b")


  # ===== 调用 AI =====
def ask_ai(prompt):
    response = client.chat.completions.create(
        model="glm-4-flash",  # 免费模型
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


  # ===== 测试一下 =====
if __name__ == "__main__":
    result = ask_ai("你好，请介绍一下你自己")
    print(result)