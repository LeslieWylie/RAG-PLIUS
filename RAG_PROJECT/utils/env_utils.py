import os

from dotenv import load_dotenv

load_dotenv(override=True)

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY')
MOONSHOT_API_KEY = os.getenv('MOONSHOT_API_KEY')

MILVUS_URI = 'http://localhost:19530'  # 本地 Docker Milvus

COLLECTION_NAME = 't_collection01'
