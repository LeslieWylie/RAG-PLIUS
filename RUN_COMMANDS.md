# 运行命令指南

## 📚 导入知识库数据

### 方法一：使用脚本（推荐）

```powershell
.\import_data.ps1
```

### 方法二：手动运行（如果脚本不工作）

**步骤1：** 进入RAG_PROJECT目录
```powershell
cd RAG_PROJECT
```

**步骤2：** 设置Python路径并运行
```powershell
$env:PYTHONPATH = (Get-Location).Path
python -m documents.write_milvus
```

**步骤3：** 返回项目根目录
```powershell
cd ..
```

---

## 🚀 运行RAG工作流

### 方法一：使用快速启动脚本

```powershell
.\start.ps1
```

### 方法二：直接运行

**第一版工作流：**
```powershell
cd RAG_PROJECT
$env:PYTHONPATH = (Get-Location).Path
python -m graph.graph1
cd ..
```

**第二版工作流（推荐）：**
```powershell
cd RAG_PROJECT
$env:PYTHONPATH = (Get-Location).Path
python -m graph2.graph_2
cd ..
```

---

## ✅ 验证系统

```powershell
cd RAG_PROJECT
$env:PYTHONPATH = (Get-Location).Path
python test_setup.py
cd ..
```

---

## 📊 检查Milvus数据

```powershell
python -c "from pymilvus import MilvusClient; from RAG_PROJECT.utils.env_utils import MILVUS_URI, COLLECTION_NAME; client = MilvusClient(uri=MILVUS_URI); result = client.query(collection_name=COLLECTION_NAME, expr='', limit=1, output_fields=['count']); print('连接成功，集合:', COLLECTION_NAME)"
```

---

## 🛠️ 常用命令

**启动Milvus：**
```powershell
docker-compose up -d
```

**停止Milvus：**
```powershell
docker-compose down
```

**查看服务状态：**
```powershell
docker-compose ps
```

**查看日志：**
```powershell
docker-compose logs standalone
```

