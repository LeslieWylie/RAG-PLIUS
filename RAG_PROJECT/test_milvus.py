"""测试 Milvus 连接"""
import sys
sys.path.insert(0, '.')

from pymilvus import connections

# 测试不同的连接地址
test_uris = [
    'http://localhost:19530',
    'http://127.0.0.1:19530',
    'http://1.95.116.112:19530',
]

print("测试 Milvus 连接...")
print("=" * 50)

for uri in test_uris:
    try:
        connections.connect(uri=uri, timeout=5)
        print(f"✓ 成功连接到: {uri}")
        connections.disconnect(uri)
        break
    except Exception as e:
        print(f"X 连接失败 {uri}: {str(e)[:100]}")

print("\n" + "=" * 50)
print("如果所有连接都失败，请检查：")
print("1. Milvus Docker 容器是否正在运行")
print("2. Milvus 服务端口是否为 19530")
print("3. 防火墙是否允许连接")

