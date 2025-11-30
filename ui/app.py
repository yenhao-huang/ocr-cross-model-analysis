import streamlit as st
import os
from pathlib import Path
from difflib import SequenceMatcher

# 設定頁面配置
st.set_page_config(
    page_title="OCR 模型比較工具",
    page_icon="🔍",
    layout="wide"
)

# 定義模型路徑
MODELS = {
    "Gemini-3": "results/gemini",
    "GPT-5.1": "results/gpt51",
    "Qwen-3": "results/qwen"
}

def get_available_files():
    """獲取所有可用的檔案清單"""
    files = set()
    for model_path in MODELS.values():
        if os.path.exists(model_path):
            for file in os.listdir(model_path):
                if file.endswith('.txt'):
                    files.add(file)
    return sorted(list(files))

def read_file_content(model_name, filename):
    """讀取指定模型的檔案內容"""
    file_path = os.path.join(MODELS[model_name], filename)
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    return None

def calculate_similarity(text1, text2):
    """計算兩段文字的相似度"""
    if not text1 or not text2:
        return 0.0
    return SequenceMatcher(None, text1, text2).ratio() * 100

# 主標題
st.title("🔍 OCR 模型比較工具")
st.markdown("比較 **Gemini-3**、**GPT-5.1** 和 **Qwen-3** 的 OCR 識別結果")

# 側邊欄 - 檔案選擇
st.sidebar.header("📁 選擇檔案")
available_files = get_available_files()

if not available_files:
    st.error("找不到任何 OCR 結果檔案！請確認 results/ 目錄中有檔案。")
    st.stop()

selected_file = st.sidebar.selectbox(
    "選擇要比較的檔案：",
    available_files,
    index=available_files.index("得獎名單.txt") if "得獎名單.txt" in available_files else 0
)

# 側邊欄 - 顯示選項
st.sidebar.header("⚙️ 顯示選項")
show_similarity_scores = st.sidebar.checkbox("顯示相似度分數", value=True)

# 讀取三個模型的內容
gemini_content = read_file_content("Gemini-3", selected_file)
gpt51_content = read_file_content("GPT-5.1", selected_file)
qwen_content = read_file_content("Qwen-3", selected_file)

# 檢查檔案是否存在
exists = {
    "Gemini-3": gemini_content is not None,
    "GPT-5.1": gpt51_content is not None,
    "Qwen-3": qwen_content is not None
}

if not any(exists.values()):
    st.warning(f"無法找到 {selected_file} 的任何模型結果")
    st.stop()

# 顯示檔案狀態
st.markdown(f"### 📄 檔案：`{selected_file}`")
col_status1, col_status2, col_status3 = st.columns(3)
with col_status1:
    st.metric("Gemini-3", "✅ 存在" if exists["Gemini-3"] else "❌ 不存在")
with col_status2:
    st.metric("GPT-5.1", "✅ 存在" if exists["GPT-5.1"] else "❌ 不存在")
with col_status3:
    st.metric("Qwen-3", "✅ 存在" if exists["Qwen-3"] else "❌ 不存在")

# 計算相似度
if show_similarity_scores and all(exists.values()):
    st.markdown("### 📊 相似度分析")
    col_sim1, col_sim2, col_sim3 = st.columns(3)

    sim_g_gpt = calculate_similarity(gemini_content, gpt51_content)
    sim_g_q = calculate_similarity(gemini_content, qwen_content)
    sim_gpt_q = calculate_similarity(gpt51_content, qwen_content)

    with col_sim1:
        st.metric("Gemini-3 vs GPT-5.1", f"{sim_g_gpt:.2f}%")
    with col_sim2:
        st.metric("Gemini-3 vs Qwen-3", f"{sim_g_q:.2f}%")
    with col_sim3:
        st.metric("GPT-5.1 vs Qwen-3", f"{sim_gpt_q:.2f}%")

# 顯示完整內容
st.markdown("---")
st.markdown("### 📝 OCR 識別結果對比")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("#### 🤖 Gemini-3")
    if gemini_content:
        st.text_area(
            "Gemini-3 結果",
            gemini_content,
            height=600,
            label_visibility="collapsed"
        )
    else:
        st.warning("檔案不存在")

with col2:
    st.markdown("#### 🤖 GPT-5.1")
    if gpt51_content:
        st.text_area(
            "GPT-5.1 結果",
            gpt51_content,
            height=600,
            label_visibility="collapsed"
        )
    else:
        st.warning("檔案不存在")

with col3:
    st.markdown("#### 🤖 Qwen-3")
    if qwen_content:
        st.text_area(
            "Qwen-3 結果",
            qwen_content,
            height=600,
            label_visibility="collapsed"
        )
    else:
        st.warning("檔案不存在")

# 頁腳
st.markdown("---")
st.markdown("*OCR 模型比較工具 - 比較不同 AI 模型的文字識別結果*")
