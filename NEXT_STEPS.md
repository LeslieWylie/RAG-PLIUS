# 检查检索和回答

先按[快速开始](QUICK_START.md#从示例开始)解析文档。问答前需要一个可用的 Milvus 索引。若尚未导入，先检查目标集合，再按[写入说明](README.md#写入-milvus可选)操作。导入会删除并重建同名集合。

## 用原文核对一次回答

1. 在[示例文档](RAG_PROJECT/datas/md/tech_report_0tfhhamx.md)中选一个能定位到段落的问题，例如“等离子体处理如何改变材料表面性质？”
2. 运行[工作流](README.md#运行-rag-工作流)，对照原文检查检索段落、处理条件和结论。使用增强版时，留意回答是否依赖网络搜索。
3. 再问一个原文没有提供细节的问题，检查回答是否标明缺少依据。

以下问题适合在导入更多半导体资料后试用。

- 光刻胶的主要成分是什么？
- 芯片测试过程中需要注意哪些问题？
- 不同封装技术各有哪些优缺点？

## 在仓库根目录查看服务和集合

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

## 排查问题

- 连接失败时，核对 Milvus 服务状态、端口和 [MILVUS_URI](RAG_PROJECT/utils/env_utils.py)。
- 检索不到内容时，先确认当前 `COLLECTION_NAME` 对应导入时使用的集合，再检查文档路径和导入日志。
- 模型调用失败时，检查本地 `.env`、网络和服务额度。部署问题见[部署说明](DEPLOYMENT.md#常见问题)。

## 调整检索和生成

- [检索工具](RAG_PROJECT/tools/retriever_tools.py)控制查询和返回的段落。
- [模型配置](RAG_PROJECT/llm_models/all_llm.py)决定生成答案时使用的模型。
- [增强工作流](RAG_PROJECT/graph2/)包含问题路由、文档筛选、重写和回答质量检查。
