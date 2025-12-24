from langchain_core.tools import create_retriever_tool
from documents.milvus_db import MilvusVectorSave

# 延迟初始化，避免导入时连接失败
_mv = None
_retriever = None
_retriever_tool = None

def _init_retriever():
    """初始化检索器和工具（延迟加载）"""
    global _mv, _retriever, _retriever_tool
    if _retriever is None:
        _mv = MilvusVectorSave()
        _mv.create_connection()
        _retriever = _mv.vector_store_saved.as_retriever(
            search_type='similarity',  # 仅返回相似度超过阈值的文档
            search_kwargs={
                "k": 4,
                "score_threshold": 0.1,
                "ranker_type": "rrf",
                "ranker_params": {"k": 100},
                'filter': {"category": "content"}
            }
        )
        _retriever_tool = create_retriever_tool(
            _retriever,
            'rag_retriever',
            '搜索并返回关于 半导体和芯片 的信息, 内容涵盖：半导体和芯片的封装、测试、光刻胶等'
        )

class LazyRetriever:
    """懒加载检索器包装类"""
    def invoke(self, *args, **kwargs):
        _init_retriever()
        return _retriever.invoke(*args, **kwargs)
    
    def __getattr__(self, name):
        _init_retriever()
        return getattr(_retriever, name)

class LazyRetrieverTool:
    """懒加载检索工具包装类"""
    def __init__(self):
        self._tool = None
    
    def _get_tool(self):
        """获取真正的工具对象"""
        if self._tool is None:
            _init_retriever()
            self._tool = _retriever_tool
        return self._tool
    
    def invoke(self, *args, **kwargs):
        return self._get_tool().invoke(*args, **kwargs)
    
    def __getattr__(self, name):
        # 让工具对象的所有属性都可以访问
        return getattr(self._get_tool(), name)
    
    def __call__(self, *args, **kwargs):
        # 支持直接调用
        return self._get_tool()(*args, **kwargs)

# 导出懒加载对象
retriever = LazyRetriever()
retriever_tool = LazyRetrieverTool()

# 为了兼容 bind_tools，提供一个函数来获取真正的工具
def get_retriever_tool():
    """获取真正的检索工具（用于 bind_tools）"""
    _init_retriever()
    return _retriever_tool