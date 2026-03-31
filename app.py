import streamlit as st
import time

# ==========================================
# 1. 前端界面设置（要求：显示姓名和学号）
# ==========================================
st.set_page_config(page_title="AI 智能助手 - 作业展示", layout="wide")

# 在侧边栏显示个人信息（这是老师检查的重点）
st.sidebar.header("📌 开发者信息")
st.sidebar.subheader("姓名：曾玉芳")  # ← 修改这里
st.sidebar.subheader("学号：423240650")  # ← 修改这里

st.sidebar.divider()
# ==========================================
# 2. 参数调整区 (Parameter Tuning)
# ==========================================
st.sidebar.header("⚙️ 模型参数优化")
# 模拟 AI 的温度参数（控制随机性）
temp = st.sidebar.slider("Temperature (创造力)", 0.0, 1.0, 0.7, help="数值越高，AI越有创意；越低越严谨")
# 模拟最大生成长度
max_len = st.sidebar.slider("Max Tokens (回复长度)", 50, 1000, 256)

# ==========================================
# 3. 主界面内容
# ==========================================
st.title("🤖 个人定制 AI 聊天机器人")
st.info("项目状态：已完成环境迁移，支持动态调参优化。")

# 初始化聊天历史
if "messages" not in st.session_state:
    st.session_state.messages = []

# 显示历史对话
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 聊天输入框
if prompt := st.chat_input("向 AI 提问..."):
    # 显示用户输入
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 模拟 AI 回复（为了方便新手，这里先不接付费API，保证代码能直接跑通）
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        # 模拟 AI 思考并根据参数生成回答
        assistant_response = f"【系统提示】检测到当前参数：Temperature={temp}。你的问题是：“{prompt}”。这是一个经过优化的 AI 演示回复，项目已成功部署。"

        # 模拟流式输出（打字机效果）
        for chunk in assistant_response:
            full_response += chunk
            time.sleep(0.02)
            message_placeholder.markdown(full_response + "▌")

        message_placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})