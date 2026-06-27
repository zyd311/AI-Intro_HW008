import streamlit as st
from rag_engine import add_doc_to_kb, search_kb, generate_answer

# 页面基础配置
st.set_page_config(page_title="AI导论课程知识库问答助手", layout="wide")
st.title("📚 人工智能导论课程RAG问答系统")
st.subheader("上传课件/作业文档，精准解答课程知识点")

# 侧边栏：文件上传区域
with st.sidebar:
    st.header("文档上传区")
    uploaded_file = st.file_uploader("上传PDF课程资料", type="pdf")
    if uploaded_file is not None:
        if st.button("存入知识库"):
            from file_parser import parse_pdf
            file_text = parse_pdf(uploaded_file)
            add_doc_to_kb(file_text, uploaded_file.name)
            st.success(f"✅ {uploaded_file.name} 已加载至课程知识库！")

# 主页面对话交互区域
user_query = st.chat_input("输入你的AI导论课程问题（如：RAG是什么、YOLO目标检测）")
if user_query:
    st.chat_message("user").write(user_query)
    # 检索知识库
    context_list = search_kb(user_query)
    ans = generate_answer(user_query, context_list)
    st.chat_message("assistant").write(ans)