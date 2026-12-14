import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量（读取你的密钥）
load_dotenv()

# 根据你 .env 里填的变量名来读取（你填的是 DEEPSEEK_API_KEY）
API_KEY = os.getenv("DEEPSEEK_API_KEY") or os.getenv("QWEN_API_KEY")
client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com/v1")

def test_image():
    print("【测试图片】准备读取 data/pic1.jpg ...")
    if not os.path.exists("data/pic1.jpg"):
        print("❌ 缺少素材：请把图片放入 data/pic1.jpg")
        return
    print("✅ 找到图片，下周课上我们将接入云端多模态模型进行识图。")

def test_audio():
    print("【测试音频】准备读取 data/student_speech.mp3 ...")
    # 这里同时兼容 mp3 和 m4a，防止你的录音格式转换没成功
    if os.path.exists("data/student_speech.mp3"):
        print("✅ 找到录音 (mp3)，下周课上我们将进行语音转文字测试。")
    elif os.path.exists("data/student_speech.m4a"):
        print("✅ 找到录音 (m4a格式)，下周课上我们将进行语音转文字测试。")
    else:
        print("❌ 缺少素材：请把录音放入 data/student_speech.mp3 或 m4a")

if __name__ == "__main__":
    test_image()
    test_audio()
