from pypinyin import pinyin, Style

def get_pinyin(text):
    """改造1：封装注音函数，支持 HSK 教学"""
    # 改造2：强制使用数字声调 TONE3，更适合教学
    result = pinyin(text, style=Style.TONE3)
    
    # 改造3：输出“汉字-拼音”对齐列表，方便教师逐字核对
    chars = list(text)
    aligned = [f"{c} -> {r[0]}" for c, r in zip(chars, result)]
    return aligned

if __name__ == "__main__":
    text = "愚公移山"
    print("=== 原项目 pypinyin 真实运行结果 ===")
    aligned = get_pinyin(text)
    for item in aligned:
        print(item)
