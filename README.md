# 半导体文档问答

[快速开始](QUICK_START.md) · [示例文档](RAG_PROJECT/datas/md/tech_report_0tfhhamx.md) · [部署说明](DEPLOYMENT.md) · [检查检索结果](NEXT_STEPS.md)

从半导体工艺文档中检索相关段落，再用 LangGraph 组织问答。可以先用仓库自带的等离子体处理文档检查分段效果，再配置 Milvus 进行检索。

- **混合检索**：Milvus 中同时使用稠密向量（BGE 中文向量）和稀疏向量（BM25）进行融合检索（RRF 排序）。
- **LangGraph 工作流**：提供两套 RAG 工作流，包含文档相关性评估、查询重写、网络搜索、幻觉检测与答案质量评估等。
- **文档解析与语义切分**：对 Markdown 文档进行结构化解析与语义分块，适配长文档。
- **多进程写入**：支持多进程批量将大量 Markdown 文档写入 Milvus。

## 项目结构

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

在 PowerShell 中克隆项目，并在仓库根目录创建虚拟环境。

```powershell
git clone https://github.com/YaoleWu/RAG-PLIUS.git
cd RAG-PLIUS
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

### 2. 安装依赖

在虚拟环境中执行：

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

在项目根目录复制 [env.example](env.example)，编辑本地的 `.env`。已有配置时跳过复制。

```powershell
Copy-Item env.example .env
```

- 默认问答模型使用 Moonshot，请在本地填写 `MOONSHOT_API_KEY`。
- 语义分块优先使用已配置的 OpenAI 嵌入模型，也可以使用本地 BGE。详见[嵌入配置](RAG_PROJECT/llm_models/embeddings_model.py)。

Milvus 相关配置在 `RAG_PROJECT/utils/env_utils.py` 中：

- `MILVUS_URI`：Milvus 服务地址
- `COLLECTION_NAME`：集合名称

如需修改，请直接编辑该文件。

---

## 先解析一份示例文档

激活虚拟环境并完成模型配置后，从仓库根目录进入 `RAG_PROJECT`。后面的 Python 命令都在这个子目录中运行，这样 Python 才能找到 `documents`、`graph` 和 `utils`。

```powershell
cd RAG_PROJECT
python -m documents.markdown_parser
```

脚本会读取[等离子体处理示例](RAG_PROJECT/datas/md/tech_report_0tfhhamx.md)，打印分段标题、元数据和正文。此步骤不写入 Milvus。语义切分可能会加载向量模型或调用已配置的服务。

## 写入 Milvus（可选）

> **写入前先确认集合。** [导入代码](RAG_PROJECT/documents/milvus_db.py)会删除并重建同名集合。请使用独立的演示库，并在 [env_utils.py](RAG_PROJECT/utils/env_utils.py) 中设置未使用的 `COLLECTION_NAME`。已有可用索引时跳过本节。

选择一种导入方式。单文件命令需要明确提供 Markdown 路径。

```powershell
python -m documents.milvus_db datas/md/tech_report_0tfhhamx.md
```

批量导入会处理 [datas/md](RAG_PROJECT/datas/md/) 下的全部文档。

```powershell
python -m documents.write_milvus
```

可以先问“等离子体处理如何改变材料表面性质？”，核对检索结果和上面的示例原文。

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
python -m graph.graph1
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
python -m graph2.graph_2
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
