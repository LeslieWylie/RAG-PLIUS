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

### 运行RAG工作流
```powershell
# 激活虚拟环境
.\.venv\Scripts\Activate.ps1

# 第一版工作流
python -m RAG_PROJECT.graph.graph1

# 第二版工作流
python -m RAG_PROJECT.graph2.graph_2
```

### 导入知识库数据
```powershell
python -m RAG_PROJECT.documents.write_milvus
```

## 配置说明

编辑 `.env` 文件配置API密钥：

```env
MOONSHOT_API_KEY=你的密钥  # 必需
OPENAI_API_KEY=你的密钥    # 可选
DEEPSEEK_API_KEY=你的密钥  # 可选
```

## 常见问题

- **Docker未运行**：启动Docker Desktop
- **端口被占用**：检查19530端口是否被其他程序占用
- **API密钥错误**：检查.env文件中的密钥格式

详细文档请查看 `DEPLOYMENT.md`

