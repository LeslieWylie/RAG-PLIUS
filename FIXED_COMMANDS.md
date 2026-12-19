# 修复后的正确命令

## 🗑️ 删除Milvus集合

> 本页只适用于可以清空的测试集合。首次运行请使用[快速开始](QUICK_START.md)，已有数据请先备份。

### 方法一：使用脚本（推荐）

```powershell
# 从项目根目录运行
.\delete_collection.ps1
```

### 方法二：手动运行

**从项目根目录运行：**

```powershell
# 删除集合
python -c "from pymilvus import MilvusClient; from RAG_PROJECT.utils.env_utils import MILVUS_URI, COLLECTION_NAME; client = MilvusClient(uri=MILVUS_URI); collections = client.list_collections(); client.drop_collection(COLLECTION_NAME) if COLLECTION_NAME in collections else None; print('集合已删除')"
```

**或者从RAG_PROJECT目录运行（使用相对导入）：**

```powershell
cd RAG_PROJECT
$env:PYTHONPATH = (Get-Location).Path
python -c "from pymilvus import MilvusClient; from utils.env_utils import MILVUS_URI, COLLECTION_NAME; client = MilvusClient(uri=MILVUS_URI); collections = client.list_collections(); client.drop_collection(COLLECTION_NAME) if COLLECTION_NAME in collections else None; print('集合已删除')"
cd ..
```

---

## 📚 重新导入数据（完整流程）

### 步骤1：删除旧集合

```powershell
# 从项目根目录
.\delete_collection.ps1
```

### 步骤2：导入数据

```powershell
.\import_data.ps1
```

**或者手动运行：**

```powershell
cd RAG_PROJECT
$env:PYTHONPATH = (Get-Location).Path
python -m documents.write_milvus
cd ..
```

---

## 🚀 运行RAG工作流

### 从项目根目录：

```powershell
cd RAG_PROJECT
$env:PYTHONPATH = (Get-Location).Path
python -m graph.graph1
# 或
python -m graph2.graph_2
cd ..
```

### 或使用快速启动脚本：

```powershell
.\start.ps1
```

---

## ⚠️ 重要提示

1. **从项目根目录运行**：使用 `from RAG_PROJECT.xxx` 导入
2. **从RAG_PROJECT目录运行**：使用 `from xxx` 导入，并设置 `$env:PYTHONPATH`

---

## 📝 快速参考

```powershell
# 删除集合（项目根目录）
.\delete_collection.ps1

# 导入数据（项目根目录）
.\import_data.ps1

# 运行工作流（项目根目录）
.\start.ps1
```
