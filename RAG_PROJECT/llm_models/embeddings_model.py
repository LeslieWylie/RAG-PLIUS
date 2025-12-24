from langchain_openai import OpenAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from utils.env_utils import OPENAI_API_KEY

# OpenAI 嵌入模型（可选，如果没有 API key 则使用 BGE）
if OPENAI_API_KEY:
    try:
        openai_embedding = OpenAIEmbeddings(
            openai_api_key=OPENAI_API_KEY,
            openai_api_base="https://xiaoai.plus/v1"
        )
    except Exception:
        openai_embedding = None
else:
    openai_embedding = None

model_name = "BAAI/bge-small-zh-v1.5"
model_kwargs = {"device": "cpu"}
encode_kwargs = {"normalize_embeddings": True}
bge_embedding = HuggingFaceEmbeddings(
    model_name=model_name, model_kwargs=model_kwargs, encode_kwargs=encode_kwargs
)