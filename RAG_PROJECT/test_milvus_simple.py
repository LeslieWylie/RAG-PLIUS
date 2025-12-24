# -*- coding: utf-8 -*-
"""测试 Milvus 连接"""
import sys
import time
sys.path.insert(0, '.')

from pymilvus import connections, utility

# 测试本地连接
uri = 'http://localhost:19530'

print("等待 Milvus 启动...")
time.sleep(3)

print(f"尝试连接到: {uri}")
try:
    connections.connect(uri=uri, timeout=10)
    print("连接成功！")
    
    # 列出所有集合
    collections = utility.list_collections()
    print(f"当前集合数量: {len(collections)}")
    if collections:
        print(f"集合列表: {collections}")
    
    connections.disconnect(uri)
    print("测试完成！")
except Exception as e:
    print(f"连接失败: {e}")

