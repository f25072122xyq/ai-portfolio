import os
import sys
import streamlit as st
from pypinyin import pinyin, Style

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

try:
    import weekpath
    weekpath.load_env()
except Exception:
    pass

st.set_page_config(page_title="华文小助手 v2.0", page_icon="📚")
st.title("华文小助手 · 国际中文备课 Agent v2.0")
st.caption("整合 RAG 知识库、多步规划与拼音注音（独立优化版）")

lesson = st.text_input("输入课文名称", "愚公移山")
use_rag = st.checkbox("启用知识库（RAG）", value=True)
engine = st.radio("引擎", ["本地优先", "云端优先"], index=0)
auto_confirm = st.checkbox("自动执行（关闭则每步打印待人工确认）", value=True)

tab1, tab2 = st.tabs(["🧠 生成备课方案", "📖 拼音注音工具"])

with tab1:
    if st.button("生成备课方案"):
        prefer = "local" if engine == "本地优先" else "api"
        try:
            from planner_agent import planner_agent
            from llm import LLM
            if not use_rag:
                with st.spinner("请求模型中..."):
                    out = LLM().ask("请为《%s》写一份备课方案。" % lesson, prefer=prefer)
            else:
                with st.spinner("检索知识库并规划中..."):
                    out = planner_agent(lesson, auto_confirm=auto_confirm, prefer=prefer)
            st.markdown(out)
        except Exception as e:
            st.error(f"运行失败: {e}")
            st.info("常见原因：本地 Ollama 未启动 / 未 ollama pull nomic-embed-text / API 密钥未设置。")

with tab2:
    text = st.text_input("输入汉字进行数字声调注音", value="愚公移山")
    if text:
        res = pinyin(text, style=Style.TONE3)
        aligned = [f"{c} -> {r[0]}" for c, r in zip(text, res)]
        st.success("注音结果：")
        st.write("  |  ".join(aligned))
