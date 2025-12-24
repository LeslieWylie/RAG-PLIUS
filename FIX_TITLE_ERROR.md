# 修复title字段缺失错误

## 问题描述

导入数据时出现错误：
```
DataNotMatchException: Insert missed an field `title` to collection without set nullable==true or set default_value
```

## 原因

某些文档在解析时没有提取到 `title` 字段，但Milvus集合schema要求 `title` 字段必须有值。

## 已修复

1. **在 `markdown_parser.py` 中**：确保所有文档都有 `title` 字段
2. **在 `milvus_db.py` 中**：添加文档前再次检查并补充缺失的字段

## 重新导入数据

修复后，需要重新导入数据：

```powershell
# 方法1：使用脚本
.\import_data.ps1

# 方法2：手动运行
cd RAG_PROJECT
$env:PYTHONPATH = (Get-Location).Path
python -m documents.write_milvus
cd ..
```

**注意**：如果之前已经创建了集合，可能需要先删除旧集合：

```powershell
python -c "from pymilvus import MilvusClient; from RAG_PROJECT.utils.env_utils import MILVUS_URI, COLLECTION_NAME; client = MilvusClient(uri=MILVUS_URI); client.drop_collection(COLLECTION_NAME); print('集合已删除')"
```

然后重新运行导入脚本，它会自动创建新集合。

