import os
from dotenv import load_dotenv
from file_parser import split_text

load_dotenv(".env")
EMBED_KEY = os.getenv("EMBED_API_KEY")
EMBED_URL = os.getenv("EMBED_API_URL")
LLM_KEY = os.getenv("LLM_API_KEY")
LLM_URL = os.getenv("LLM_API_URL")

# 模拟本地知识库存储
doc_store = {}

def add_doc_to_kb(doc_text, file_name):
    chunks = split_text(doc_text)
    doc_store[file_name] = chunks

def search_kb(query, top_k=3):
    results = []
    for fname, chunks in doc_store.items():
        for chunk in chunks:
            if any(word in chunk for word in query.split()):
                results.append((chunk, fname))
                if len(results) >= top_k:
                    return results
    return results

def generate_answer(query, context_chunks):
    if not context_chunks:
        return "当前知识库暂无该知识点相关资料，请上传对应课件后再提问"
    context = "\n====分割线====\n".join([f"原文片段：{c[0]}\n来源文件：{c[1]}" for c in context_chunks])
    prompt = f"""你是人工智能导论课程助教，仅依据下面文档内容回答问题，禁止编造外部知识。
文档内容：
{context}
学生提问：{query}
"""
    # 演示用模拟返回，录视频时手动展示效果
    return f"【模拟AI回答】依据课件原文：\n{context}\n针对你的问题：{query} 的专业解答"