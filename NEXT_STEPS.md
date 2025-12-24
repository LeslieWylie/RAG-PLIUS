# 接下来该做什么？ - 完整操作指南

## 📋 当前状态检查

✅ **已完成：**
- Docker和Milvus服务已启动并运行正常
- Python环境已配置
- API密钥已配置
- 项目依赖已安装

---

## 🚀 第一步：验证系统配置

运行测试脚本，确保所有组件正常工作：

```powershell
# 激活虚拟环境（如果还没激活）
.\.venv\Scripts\Activate.ps1

# 运行系统测试
python -m RAG_PROJECT.test_setup
```

**预期结果：** 所有测试项应该显示 ✓ 通过

如果测试失败，请检查：
- Milvus服务是否运行：`docker-compose ps`
- API密钥是否正确：检查 `.env` 文件

---

## 📚 第二步：导入知识库数据（重要！）

**注意：** 如果知识库为空，RAG系统无法检索到任何信息。

### 方式一：导入示例数据（推荐首次使用）

项目已包含示例文档，可以直接导入：

```powershell
python -m RAG_PROJECT.documents.write_milvus
```

这会导入 `RAG_PROJECT/datas/md/` 目录下的所有Markdown文档。

### 方式二：导入单个文件测试

编辑 `RAG_PROJECT/documents/milvus_db.py`，修改文件路径：

```python
file_path = r'你的文件路径.md'
```

然后运行：

```powershell
python -m RAG_PROJECT.documents.milvus_db
```

### 方式三：导入你自己的文档

1. 将你的Markdown文档放入 `RAG_PROJECT/datas/md/` 目录
2. 运行批量导入：

```powershell
python -m RAG_PROJECT.documents.write_milvus
```

**验证数据导入：**

```powershell
python -c "from pymilvus import MilvusClient; from RAG_PROJECT.utils.env_utils import MILVUS_URI, COLLECTION_NAME; client = MilvusClient(uri=MILVUS_URI); count = client.query(collection_name=COLLECTION_NAME, expr='', output_fields=['count(*)']); print(f'文档数量: {count}')"
```

---

## 🎯 第三步：运行RAG工作流

### 方式一：使用快速启动脚本（推荐）

```powershell
.\start.ps1
```

然后选择：
- **选项1**：第一版工作流（graph1）- 简化版，适合快速测试
- **选项2**：第二版工作流（graph2）- 增强版，带质量评估
- **选项3**：Agent形式RAG - 支持对话历史

### 方式二：直接运行工作流

**第一版工作流（graph1）：**

```powershell
python -m RAG_PROJECT.graph.graph1
```

特点：
- 简单直接
- 自动判断文档相关性
- 不相关时自动重写查询

**第二版工作流（graph2）：**

```powershell
python -m RAG_PROJECT.graph2.graph_2
```

特点：
- 智能路由（向量库 vs 网络搜索）
- 文档相关性过滤
- 幻觉检测
- 答案质量评估
- 自动优化查询

### 使用示例

运行后，系统会提示：

```
用户：
```

输入你的问题，例如：
- "什么是光刻胶？"
- "半导体封装有哪些类型？"
- "芯片测试的流程是什么？"

输入 `q`、`exit` 或 `quit` 退出。

---

## 🔍 第四步：验证RAG功能

### 测试问题建议

1. **基础检索测试：**
   - "请介绍一下半导体封装技术"
   - "光刻胶的主要成分是什么？"

2. **深度问答测试：**
   - "芯片测试过程中需要注意哪些问题？"
   - "比较不同封装技术的优缺点"

3. **边界情况测试：**
   - 问一个知识库中没有的问题
   - 看系统如何处理

---

## 📊 查看系统状态

### 检查Milvus服务

```powershell
docker-compose ps
```

### 查看Milvus日志

```powershell
docker-compose logs standalone
```

### 查看集合信息

```powershell
python -c "from pymilvus import MilvusClient; from RAG_PROJECT.utils.env_utils import MILVUS_URI, COLLECTION_NAME; client = MilvusClient(uri=MILVUS_URI); print('集合列表:', client.list_collections())"
```

---

## 🛠️ 常见问题处理

### 问题1：知识库为空，无法检索

**解决：** 运行数据导入脚本（见第二步）

### 问题2：Milvus连接失败

**解决：**
```powershell
# 检查服务状态
docker-compose ps

# 如果服务未运行，重启
docker-compose restart

# 如果仍有问题，重新部署
.\fix-containers.ps1
```

### 问题3：API调用失败

**解决：**
- 检查 `.env` 文件中的API密钥
- 确认API密钥有效且有足够余额
- 检查网络连接

### 问题4：导入数据时出错

**解决：**
- 检查Markdown文件格式是否正确
- 确认文件路径正确
- 查看错误日志定位问题

---

## 🎓 下一步学习

### 1. 了解项目结构

- `RAG_PROJECT/graph/` - 第一版工作流
- `RAG_PROJECT/graph2/` - 第二版工作流（推荐）
- `RAG_PROJECT/agent/` - Agent形式RAG
- `RAG_PROJECT/documents/` - 文档处理和数据库操作

### 2. 自定义配置

- **修改LLM模型：** 编辑 `RAG_PROJECT/llm_models/all_llm.py`
- **修改检索参数：** 编辑 `RAG_PROJECT/tools/retriever_tools.py`
- **修改提示词：** 查看各工作流文件中的PromptTemplate

### 3. 扩展功能

- 添加新的文档类型支持
- 集成其他LLM模型
- 添加Web界面（FastAPI + 前端）
- 优化检索策略

---

## 📝 快速命令参考

```powershell
# 启动服务
docker-compose up -d

# 停止服务
docker-compose down
# 或
.\stop.ps1

# 运行测试
python -m RAG_PROJECT.test_setup

# 导入数据
python -m RAG_PROJECT.documents.write_milvus

# 运行工作流
.\start.ps1
# 或
python -m RAG_PROJECT.graph.graph1
python -m RAG_PROJECT.graph2.graph_2

# 修复容器问题
.\fix-containers.ps1
```

---

## 🎉 开始使用

现在你已经准备好使用RAG系统了！

**推荐流程：**
1. ✅ 运行测试验证配置
2. ✅ 导入知识库数据
3. ✅ 运行工作流开始问答
4. ✅ 根据需求调整和优化

祝你使用愉快！如有问题，请查看 `DEPLOYMENT.md` 或 `README.md`。

