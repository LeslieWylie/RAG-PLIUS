from langchain_community.tools import TavilySearchResults
from langchain_openai import ChatOpenAI

from utils.env_utils import OPENAI_API_KEY, DEEPSEEK_API_KEY, MOONSHOT_API_KEY

# 使用 Moonshot API
llm = ChatOpenAI(
    temperature=0,
    model='moonshot-v1-8k',  # Moonshot 模型，可选：moonshot-v1-8k, moonshot-v1-32k, moonshot-v1-128k
    api_key='sk-Dt2H0ycgDNe851Pr4DAKTm5ENxyxE5EWvhJdF0sYQh6SwB5O',  # Moonshot API Key
    base_url="https://api.moonshot.cn/v1")

# Tavily 搜索工具（可选，需要 TAVILY_API_KEY 环境变量）
try:
    web_search_tool = TavilySearchResults(max_results=2)
except Exception:
    web_search_tool = None  # 如果没有配置 Tavily API key，设为 None

# 备用配置（如需切换回 OpenAI）
# llm = ChatOpenAI(
#     temperature=0,
#     model='gpt-4o-mini',
#     api_key=OPENAI_API_KEY,
#     base_url="https://xiaoai.plus/v1")

# 备用配置（如需使用 DeepSeek）
# llm = ChatOpenAI(
#     temperature=0.5,
#     model='deepseek-chat',
#     api_key=DEEPSEEK_API_KEY,
#     base_url="https://api.deepseek.com")