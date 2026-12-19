# 快速开始指南

## 一键部署

```powershell
.\deploy.ps1
```

## 启动应用

```powershell
.\start.ps1
```

## 停止服务

```powershell
.\stop.ps1
```

## 手动命令

### 启动Milvus
```powershell
docker-compose up -d
```

### 检查Milvus状态
```powershell
docker-compose ps
```

### 从示例开始

先按 [README](README.md) 配置虚拟环境和模型。在仓库根目录启动 PowerShell。

```powershell
.\.venv\Scripts\Activate.ps1
cd RAG_PROJECT
python -m documents.markdown_parser
```

上面的命令只解析示例文档。若已有知识库，可在同一目录选择一套工作流运行。

```powershell
python -m graph.graph1
# 或
python -m graph2.graph_2
```

首次导入请先阅读[写入说明](README.md#写入-milvus可选)。导入脚本会删除并重建同名集合。

配置项见 [env.example](env.example)，实际值填入本地的 `.env`。

## 常见问题

- **Docker未运行**：启动Docker Desktop
- **端口被占用**：检查19530端口是否被其他程序占用
- **API密钥错误**：检查.env文件中的密钥格式

详细文档请查看 `DEPLOYMENT.md`
