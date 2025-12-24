# RAG企业知识库项目部署指南

## 快速部署

### 方式一：使用部署脚本（推荐）

在项目根目录执行：

```powershell
.\deploy.ps1
```

脚本会自动完成：
- ✅ 检查Docker和Python环境
- ✅ 创建/激活虚拟环境
- ✅ 安装Python依赖
- ✅ 创建.env配置文件
- ✅ 启动Milvus数据库服务

### 方式二：手动部署

#### 1. 环境要求

- **Docker Desktop**：用于运行Milvus数据库
  - 下载地址：https://www.docker.com/products/docker-desktop
  - 确保Docker服务正在运行

- **Python 3.8+**
  - 下载地址：https://www.python.org/downloads/

#### 2. 启动Milvus数据库

```powershell
docker-compose up -d
```

等待服务启动（约1-2分钟），检查状态：

```powershell
docker-compose ps
```

所有服务状态应为 `Up` 或 `healthy`。

#### 3. 配置Python环境

创建虚拟环境：

```powershell
python -m venv .venv
```

激活虚拟环境（PowerShell）：

```powershell
.\.venv\Scripts\Activate.ps1
```

安装依赖：

```powershell
pip install -r requirements.txt
```

#### 4. 配置环境变量

复制环境变量模板：

```powershell
Copy-Item env.example .env
```

编辑 `.env` 文件，配置你的API密钥：

```env
# Moonshot API 配置（必需）
MOONSHOT_API_KEY=你的moonshot_api_key

# OpenAI API 配置（可选，用于嵌入模型）
OPENAI_API_KEY=你的openai_api_key

# DeepSeek API 配置（可选，备用 LLM）
DEEPSEEK_API_KEY=你的deepseek_api_key
```

**注意**：项目默认使用Moonshot API，必须配置 `MOONSHOT_API_KEY`。

## 验证部署

### 1. 检查Milvus连接

运行测试脚本：

```powershell
python -m RAG_PROJECT.test_setup
```

### 2. 构建知识库（可选）

如果还没有数据，可以导入示例文档：

```powershell
python -m RAG_PROJECT.documents.write_milvus
```

或导入单个文件：

编辑 `RAG_PROJECT/documents/milvus_db.py` 中的文件路径，然后运行：

```powershell
python -m RAG_PROJECT.documents.milvus_db
```

### 3. 运行RAG工作流

**第一版工作流（简化版）：**

```powershell
python -m RAG_PROJECT.graph.graph1
```

**第二版工作流（增强版）：**

```powershell
python -m RAG_PROJECT.graph2.graph_2
```

## 服务管理

### 查看服务状态

```powershell
docker-compose ps
```

### 查看服务日志

```powershell
# 查看所有服务日志
docker-compose logs

# 查看Milvus日志
docker-compose logs standalone

# 实时查看日志
docker-compose logs -f standalone
```

### 停止服务

```powershell
docker-compose down
```

### 停止并删除数据（谨慎操作）

```powershell
docker-compose down -v
```

## 常见问题

### 1. Docker服务无法启动

- 确保Docker Desktop已安装并运行
- 检查Docker Desktop的系统托盘图标
- 重启Docker Desktop

### 2. Milvus连接失败

- 检查Milvus服务是否运行：`docker-compose ps`
- 检查端口19530是否被占用
- 查看Milvus日志：`docker-compose logs standalone`
- 等待服务完全启动（首次启动需要1-2分钟）

### 3. Python依赖安装失败

- 确保使用Python 3.8+
- 升级pip：`pip install --upgrade pip`
- 使用国内镜像源（可选）：
  ```powershell
  pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
  ```

### 4. API密钥错误

- 检查 `.env` 文件是否存在
- 确认API密钥格式正确（无多余空格）
- 验证API密钥是否有效

### 5. 虚拟环境激活失败

PowerShell执行策略问题，运行：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 生产环境部署建议

### 1. Milvus集群部署

对于生产环境，建议使用Milvus集群模式而非standalone模式。参考：
- https://milvus.io/docs/install_cluster-docker.md

### 2. 环境变量管理

- 使用密钥管理服务（如Azure Key Vault、AWS Secrets Manager）
- 不要在代码中硬编码密钥
- 使用不同的环境配置文件（.env.dev, .env.prod）

### 3. 监控和日志

- 配置日志收集系统
- 监控Milvus性能指标
- 设置API调用限流

### 4. 容器化应用

可以创建应用Docker镜像，参考：

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-m", "RAG_PROJECT.main"]
```

## 技术支持

如遇到问题，请检查：
1. 项目README.md
2. Milvus官方文档：https://milvus.io/docs
3. LangChain文档：https://python.langchain.com

