from typing import List
from langchain_experimental.text_splitter import SemanticChunker

from llm_models.embeddings_model import openai_embedding, bge_embedding
from utils.log_utils import log
from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_core.documents import Document


class MarkdownParser:
    """
    专门负责markdown文件的解析和切片
    """
    def __init__(self):
        # 优先使用 OpenAI 嵌入，如果没有则使用 BGE
        embedding_model = openai_embedding if openai_embedding else bge_embedding
        self.text_splitter = SemanticChunker(
            embedding_model, breakpoint_threshold_type="percentile"
        )

    def text_chunker(self, datas: List[Document]) -> List[Document]:
        new_docs = []
        for d in datas:
            if len(d.page_content) > 5000:  # 内容超出了阈值，则按照语义再切割
                new_docs.extend(self.text_splitter.split_documents([d]))
                continue
            new_docs.append(d)
        return new_docs


    def parse_markdown_to_documents(self, md_file: str, encoding='utf-8') -> List[Document]:
        documents = self.parse_markdown(md_file)
        log.info(f'文件解析后的docs长度: {len(documents)}')

        merged_documents = self.merge_title_content(documents)

        log.info(f'文件合并后的长度: {len(merged_documents)}')

        chunk_documents = self.text_chunker(merged_documents)
        log.info(f'语义切割后的长度: {len(chunk_documents)}')
        return chunk_documents

    def parse_markdown(self, md_file: str) -> List[Document]:
        loader = UnstructuredMarkdownLoader(
            file_path=md_file,
            mode='elements',
            strategy='fast'
        )
        docs = []
        for doc in loader.lazy_load():
            docs.append(doc)

        return docs

    def merge_title_content(self, datas: List[Document]) -> List[Document]:
        merged_data = []
        parent_dict = {}  # 是一个字典，保存所有的父document， key为当前父document的ID
        
        # 从source提取文件名，用于设置默认title
        import os
        default_title = None
        if datas:
            source = datas[0].metadata.get('source', '')
            if source:
                default_title = os.path.basename(source).replace('.md', '').replace('.txt', '')
        
        for document in datas:
            metadata = document.metadata
            if 'languages' in metadata:
                metadata.pop('languages')

            parent_id = metadata.get('parent_id', None)
            category = metadata.get('category', None)
            element_id = metadata.get('element_id', None)

            if category == 'NarrativeText' and parent_id is None:  # 是否为：内容document
                # 确保有title字段
                if 'title' not in metadata or not metadata.get('title'):
                    metadata['title'] = default_title or 'Untitled'
                merged_data.append(document)
            if category == 'Title':
                document.metadata['title'] = document.page_content
                if parent_id in parent_dict:
                    document.page_content = parent_dict[parent_id].page_content + ' -> ' + document.page_content
                parent_dict[element_id] = document
            if category != 'Title' and parent_id:
                parent_dict[parent_id].page_content = parent_dict[parent_id].page_content + ' ' + document.page_content
                parent_dict[parent_id].metadata['category'] = 'content'

        # 处理字典
        if parent_dict is not None:
            for doc in parent_dict.values():
                # 确保所有从parent_dict来的文档都有title
                if 'title' not in doc.metadata or not doc.metadata.get('title'):
                    doc.metadata['title'] = default_title or 'Untitled'
            merged_data.extend(parent_dict.values())

        return merged_data


if __name__ == '__main__':
    from pathlib import Path

    sample = Path(__file__).resolve().parents[1] / "datas" / "md" / "tech_report_0tfhhamx.md"
    file_path = str(sample)
    parser = MarkdownParser()
    docs = parser.parse_markdown_to_documents(file_path)
    for item in docs:
        print(f"元数据: {item.metadata}")
        print(f"标题: {item.metadata.get('title', None)}")
        print(f"doc的内容: {item.page_content}\n")
        print("------" * 10)
