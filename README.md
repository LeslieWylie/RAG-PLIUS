## 项目简介

本项目是一个基于 **LangChain + LangGraph + Milvus** 的企业级 RAG（Retrieval-Augmented Generation）知识库系统，主要面向 **半导体与芯片** 领域文档（封装、测试、光刻、光刻胶等），支持从本地 Markdown 文档构建向量知识库，并通过智能问答接口进行检索与生成。

核心特点：
- **混合检索**：Milvus 中同时使用稠密向量（BGE 中文向量）和稀疏向量（BM25）进行融合检索（RRF 排序）。
- **LangGraph 工作流**：提供两套 RAG 工作流，包含文档相关性评估、查询重写、网络搜索、幻觉检测与答案质量评估等。
- **文档解析与语义切分**：对 Markdown 文档进行结构化解析与语义分块，适配长文档。
- **多进程写入**：支持多进程批量将大量 Markdown 文档写入 Milvus。

目录结构（核心部分）：
- `RAG_PROJECT/agent/`：基于 LangChain Agent 的 RAG 智能体。
- `RAG_PROJECT/graph/`：第一版 RAG 流程（简化版工作流）。
- `RAG_PROJECT/graph2/`：第二版 RAG 流程（带路由与评估的增强版工作流）。
- `RAG_PROJECT/documents/`：Markdown 解析、Milvus 读写与批量导入。
- `RAG_PROJECT/llm_models/`：LLM 与向量模型配置（Moonshot + BGE）。
- `RAG_PROJECT/tools/`：统一的检索工具封装。
- `RAG_PROJECT/utils/`：日志、环境变量等工具函数。

---

## 环境准备

### 1. 创建并激活虚拟环境

项目根目录已为你创建虚拟环境 `.venv`，如需手动创建，可执行：

```powershell
cd D:\RAG企业知识库项目
python -m venv .venv
```

激活虚拟环境（PowerShell）：

```powershell
.\.venv\Scripts\Activate.ps1
```

CMD：

```cmd
.venv\Scripts\activate.bat
```

退出虚拟环境：

```powershell
deactivate
```

### 2. 安装依赖

在虚拟环境中执行：

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

在项目根目录创建 `.env` 文件（可参考 `.env.example`），内容示例：

```env
# Moonshot API 配置（必需）
MOONSHOT_API_KEY=sk-Dt2H0ycgDNe851Pr4DAKTm5ENxyxE5EWvhJdF0sYQh6SwB5O

# OpenAI API 配置（可选，用于嵌入模型）
OPENAI_API_KEY=你的openai_api_key

# DeepSeek API 配置（可选，备用 LLM）
DEEPSEEK_API_KEY=你的deepseek_api_key
```

**注意**：
- 项目默认使用 **Moonshot API** 作为 LLM（模型：`moonshot-v1-8k`）
- 如需切换模型，可修改 `RAG_PROJECT/llm_models/all_llm.py` 中的 `model` 参数（可选：`moonshot-v1-8k`、`moonshot-v1-32k`、`moonshot-v1-128k`）
- 嵌入模型使用 BGE-small-zh-v1.5（本地模型），如需使用 OpenAI 嵌入，需要配置 `OPENAI_API_KEY`

Milvus 相关配置在 `RAG_PROJECT/utils/env_utils.py` 中：

- `MILVUS_URI`：Milvus 服务地址
- `COLLECTION_NAME`：集合名称

如需修改，请直接编辑该文件。

---

## 构建知识库

### 1. 准备 Markdown 文档

将企业知识文档（Markdown）放入目录（示例）：

- `RAG_PROJECT/datas/md/`

项目中已提供若干示例文件（如 `overview.md`、`product_faq.md` 等，可作为模板）。

### 2. 写入 Milvus

有两种方式：

1）**单文件测试写入**  
编辑并运行 `RAG_PROJECT/documents/milvus_db.py` 中的 `__main__` 示例，指定一个 Markdown 文件路径，验证解析与写入是否正常。

2）**多进程批量导入**  
修改 `RAG_PROJECT/documents/write_milvus.py` 中：

```python
md_dir = r'你的_md_目录路径'
```

然后在项目根目录（激活虚拟环境后）运行：

```bash
python -m RAG_PROJECT.documents.write_milvus
```

---

## 运行 RAG 工作流

项目当前提供两套 RAG 流程，可按需选择。

### 1. 第一版工作流（graph1）

文件：`RAG_PROJECT/graph/graph1.py`

功能流程：
- 用户输入问题
- Agent 决定是否调用检索工具
- 检索文档
- LLM 判断文档是否相关
  - 相关 → 直接生成答案
  - 不相关 → 重写查询，再次检索

运行方式（虚拟环境已激活情况下）：

```bash
python -m RAG_PROJECT.graph.graph1
```

终端提示 `用户：` 时输入问题，输入 `q/exit/quit` 退出。

### 2. 第二版工作流（graph_2）

文件：`RAG_PROJECT/graph2/graph_2.py`

功能流程：
- 问题路由（向量库 vs 网络搜索）
- 检索文档并按相关性过滤
- 生成回答
- 幻觉检测（是否基于文档）
- 回答质量评估（是否真正回答问题）
- 如不满足要求则重写查询并再次检索

运行方式：

```bash
python -m RAG_PROJECT.graph2.graph_2
```

该脚本会在终端打印各节点执行情况，并输出最终回答。

---

## 使用 Agent 形式的 RAG

文件：`RAG_PROJECT/agent/rag_agent.py`

该模块基于 LangChain Agent + Tool（Milvus 检索工具），并支持对话历史。可作为后续接入 API 或前端的基础。

你可以将其中的示例调用：

- 替换为自己的问题
- 封装为 Web 接口（如 FastAPI / Flask）

---

## 注意事项与扩展方向

- **Milvus 部署**：当前配置使用 HTTP URI，请确保 Milvus 服务已正确启动，并开放对应端口。
- **费用控制**：默认使用 Moonshot API，可按需切换到 OpenAI、DeepSeek 或本地模型（需调整 `llm_models/all_llm.py`）。
- **领域扩展**：目前提示词和路由逻辑偏向半导体领域，如需扩展到其他行业，可修改：
  - 检索工具描述（`tools/retriever_tools.py`）
  - 路由提示词（`graph2/query_route_chain.py`）
  - 评分提示词（`graph2/grader_chain.py` 等）

后续如果你希望，我也可以帮你：
- 封装一个统一的 API 服务（例如基于 FastAPI）。
- 加一个简单的 Web 前端聊天界面。


