from typing import List

from langchain_core.documents import Document
from langchain_milvus import Milvus, BM25BuiltInFunction
from pymilvus import IndexType, MilvusClient, Function
from pymilvus.client.types import MetricType, DataType, FunctionType

from documents.markdown_parser import MarkdownParser
from llm_models.embeddings_model import bge_embedding
from utils.env_utils import MILVUS_URI, COLLECTION_NAME


class MilvusVectorSave:
    """把新的document数据插入到数据库中"""

    def __init__(self) -> object:
        """自定义collection的索引"""
        self.vector_store_saved: Milvus = None

    def create_collection(self):
        client = MilvusClient(uri=MILVUS_URI)
        schema = client.create_schema()
        schema.add_field(field_name='id', datatype=DataType.INT64, is_primary=True, auto_id=True)
        schema.add_field(field_name='text', datatype=DataType.VARCHAR, max_length=6000, enable_analyzer=True,
                         analyzer_params={"tokenizer": "jieba", "filter": ["cnalphanumonly"]})
        schema.add_field(field_name='category', datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field(field_name='source', datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field(field_name='filename', datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field(field_name='filetype', datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field(field_name='title', datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field(field_name='category_depth', datatype=DataType.INT64)
        schema.add_field(field_name='sparse', datatype=DataType.SPARSE_FLOAT_VECTOR)
        schema.add_field(field_name='dense', datatype=DataType.FLOAT_VECTOR, dim=512)

        bm25_function = Function(
            name="text_bm25_emb",  # Function name
            input_field_names=["text"],  # Name of the VARCHAR field containing raw text data
            output_field_names=["sparse"],
            # Name of the SPARSE_FLOAT_VECTOR field reserved to store generated embeddings
            function_type=FunctionType.BM25,  # Set to `BM25`
        )
        schema.add_function(bm25_function)
        index_params = client.prepare_index_params()

        index_params.add_index(
            field_name="sparse",
            index_name="sparse_inverted_index",
            index_type="SPARSE_INVERTED_INDEX",  # Inverted index type for sparse vectors
            metric_type="BM25",
            params={
                "inverted_index_algo": "DAAT_MAXSCORE",
                # Algorithm for building and querying the index. Valid values: DAAT_MAXSCORE, DAAT_WAND, TAAT_NAIVE.
                "bm25_k1": 1.2,
                "bm25_b": 0.75
            },
        )
        index_params.add_index(
            field_name="dense",
            index_name="dense_inverted_index",
            index_type=IndexType.HNSW,  # Inverted index type for sparse vectors
            metric_type=MetricType.IP,
            params={"M": 16, "efConstruction": 64}  # M :邻接节点数, efConstruction: 搜索范围
        )

        if COLLECTION_NAME in client.list_collections():
            # 先释放， 再删除索引，再删除collection
            client.release_collection(collection_name=COLLECTION_NAME)
            client.drop_index(collection_name=COLLECTION_NAME, index_name='sparse_inverted_index')
            client.drop_index(collection_name=COLLECTION_NAME, index_name='dense_inverted_index')
            client.drop_collection(collection_name=COLLECTION_NAME)

        client.create_collection(
            collection_name=COLLECTION_NAME,
            schema=schema,
            index_params=index_params
        )

    def create_connection(self):
        """创建一个Connection： milvus + langchain。pip install  langchain-milvus"""
        from pymilvus import MilvusClient
        from utils.log_utils import log
        from langchain_milvus.vectorstores.milvus import Milvus as MilvusVS
        
        # 先检查集合是否存在
        client = MilvusClient(uri=MILVUS_URI)
        collection_exists = COLLECTION_NAME in client.list_collections()
        
        if collection_exists:
            # 集合已存在，使用简化配置连接
            log.info(f"集合 {COLLECTION_NAME} 已存在，直接连接")
            
            # Monkey patch: 在初始化前禁用 _create_index 方法
            original_create_index = MilvusVS._create_index
            MilvusVS._create_index = lambda self: None  # 空操作
            
            try:
                # 尝试使用完整配置
                self.vector_store_saved = Milvus(
                    embedding_function=bge_embedding,
                    collection_name=COLLECTION_NAME,
                    builtin_function=BM25BuiltInFunction(),
                    vector_field=['dense', 'sparse'],
                    consistency_level="Strong",
                    auto_id=True,
                    connection_args={"uri": MILVUS_URI}
                )
            except Exception as e:
                # 如果失败，尝试最简配置
                log.warning(f"完整配置连接失败，尝试简化连接: {str(e)[:100]}")
                try:
                    self.vector_store_saved = Milvus(
                        embedding_function=bge_embedding,
                        collection_name=COLLECTION_NAME,
                        connection_args={"uri": MILVUS_URI}
                    )
                except Exception as e2:
                    log.warning(f"简化配置也失败: {str(e2)[:100]}")
                    raise e2
            finally:
                # 恢复原始方法
                MilvusVS._create_index = original_create_index
        else:
            # 集合不存在，创建新集合
            log.info(f"集合 {COLLECTION_NAME} 不存在，创建新集合")
            self.vector_store_saved = Milvus(
                embedding_function=bge_embedding,
                collection_name=COLLECTION_NAME,
                builtin_function=BM25BuiltInFunction(),
                vector_field=['dense', 'sparse'],
                consistency_level="Strong",
                auto_id=True,
                connection_args={"uri": MILVUS_URI}
            )

    def add_documents(self, datas: List[Document]):
        """把新的document保存到Milvus中"""
        # 确保所有文档都有必需的元数据字段
        for doc in datas:
            metadata = doc.metadata
            
            # 确保title字段存在，如果没有则使用默认值
            if 'title' not in metadata or not metadata.get('title'):
                # 尝试从filename获取，如果没有则使用空字符串
                filename = metadata.get('filename', '')
                if filename:
                    # 移除文件扩展名作为默认title
                    title = filename.replace('.md', '').replace('.txt', '')
                else:
                    title = 'Untitled'
                metadata['title'] = title
            
            # 确保其他必需字段存在
            if 'category' not in metadata:
                metadata['category'] = metadata.get('category', 'content')
            if 'filename' not in metadata:
                # 从source路径提取文件名
                source = metadata.get('source', '')
                if source:
                    import os
                    metadata['filename'] = os.path.basename(source)
                else:
                    metadata['filename'] = 'unknown'
            if 'filetype' not in metadata:
                metadata['filetype'] = 'text/markdown'
            if 'category_depth' not in metadata:
                metadata['category_depth'] = 0
        
        self.vector_store_saved.add_documents(datas)



if __name__ == '__main__':
    import argparse
    from pathlib import Path

    cli = argparse.ArgumentParser(description="导入单份 Markdown，删除并重建同名 Milvus 集合。")
    cli.add_argument("markdown", help="要导入的 Markdown 文件路径")
    file_path = cli.parse_args().markdown
    if not Path(file_path).is_file():
        cli.error("找不到输入文件，请检查 Markdown 路径。")
    parser = MarkdownParser()
    docs = parser.parse_markdown_to_documents(file_path)
    if not docs:
        cli.error("没有可写入的文档，已保留现有集合。")

    # 写入Milvus数据库
    mv = MilvusVectorSave()
    mv.create_collection()
    mv.create_connection()
    mv.add_documents(docs)

    client = mv.vector_store_saved.client
    # 得到表结构
    desc_collection = client.describe_collection(
        collection_name=COLLECTION_NAME
    )
    print('表结构是: ', desc_collection)

    # 得到当前表的，所有的index
    res = client.list_indexes(
        collection_name=COLLECTION_NAME
    )
    print('表中的所有索引：', res)

    if res:
        for i in res:
            # 得到索引的描述
            desc_index = client.describe_index(
                collection_name=COLLECTION_NAME,
                index_name=i
            )
            print(desc_index)

    result = client.query(
        collection_name=COLLECTION_NAME,
        filter="category == 'Title'",  # 查询 category == 'Title' 的所有数据
        output_fields=['text', 'category', 'filename']  # 指定返回的字段
    )

    print('测试 过滤查询的结果是: ', result)
