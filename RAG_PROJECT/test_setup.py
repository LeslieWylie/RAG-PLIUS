# -*- coding: utf-8 -*-
"""
项目配置测试脚本
用于验证项目各模块是否能正常导入和配置
"""
import sys
import io
# 设置输出编码为 UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def test_llm():
    """测试 LLM 配置"""
    try:
        from llm_models.all_llm import llm
        print(f"✓ LLM 配置成功，模型: {llm.model_name}")
        return True
    except Exception as e:
        print(f"✗ LLM 配置失败: {e}")
        return False

def test_embeddings():
    """测试嵌入模型配置"""
    try:
        from llm_models.embeddings_model import bge_embedding, openai_embedding
        print(f"✓ BGE 嵌入模型配置成功")
        if openai_embedding:
            print(f"✓ OpenAI 嵌入模型配置成功")
        else:
            print(f"⚠ OpenAI 嵌入模型未配置（使用 BGE）")
        return True
    except Exception as e:
        print(f"✗ 嵌入模型配置失败: {e}")
        return False

def test_milvus():
    """测试 Milvus 连接"""
    try:
        from documents.milvus_db import MilvusVectorSave
        mv = MilvusVectorSave()
        mv.create_connection()
        print(f"✓ Milvus 连接成功")
        return True
    except Exception as e:
        print(f"⚠ Milvus 连接失败: {e}")
        print("  提示: 请确保 Milvus 服务已启动，或检查 utils/env_utils.py 中的 MILVUS_URI 配置")
        return False

def test_graph1():
    """测试 Graph1 导入"""
    try:
        from graph.graph1 import graph
        print(f"✓ Graph1 导入成功")
        return True
    except Exception as e:
        print(f"✗ Graph1 导入失败: {e}")
        return False

def test_graph2():
    """测试 Graph2 导入"""
    try:
        from graph2.graph_2 import graph
        print(f"✓ Graph2 导入成功")
        return True
    except Exception as e:
        print(f"⚠ Graph2 导入失败: {e}")
        print("  提示: 可能是 Milvus 连接问题，不影响其他功能")
        return False

def main():
    print("=" * 50)
    print("RAG 项目配置测试")
    print("=" * 50)
    print()
    
    results = []
    results.append(("LLM 配置", test_llm()))
    results.append(("嵌入模型", test_embeddings()))
    results.append(("Graph1", test_graph1()))
    results.append(("Milvus 连接", test_milvus()))
    results.append(("Graph2", test_graph2()))
    
    print()
    print("=" * 50)
    print("测试结果汇总:")
    print("=" * 50)
    for name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{name}: {status}")
    
    success_count = sum(1 for _, result in results if result)
    print(f"\n总计: {success_count}/{len(results)} 项测试通过")

if __name__ == "__main__":
    main()

