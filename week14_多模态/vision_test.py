import base64
import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

API_KEY = os.getenv("ZHIPU_API_KEY")
if not API_KEY:
    raise SystemExit("❌ 未找到 ZHIPU_API_KEY，请检查 .env 文件是否配置")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)

# 读取图片并转 base64
image_path = "data/pic1.jpg"
if not os.path.exists(image_path):
    raise SystemExit("❌ 找不到图片 data/pic1.jpg，请确认 data 文件夹在当前目录下")

with open(image_path, "rb") as f:
    img_b64 = base64.b64encode(f.read()).decode("utf-8")

print("【正在调用智谱免费视觉模型 glm-4v-flash 看图...】")

response = client.chat.completions.create(
    model="glm-4v-flash",  # 这是智谱的免费视觉模型
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "请基于这张图片，出一道 HSK4 级的看图写话练习题，并附上三条评分要点。"
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{img_b64}"
                    }
                }
            ]
        }
    ]
)

print("\n=== AI 看图出题结果 ===")
print(response.choices[0].message.content)
