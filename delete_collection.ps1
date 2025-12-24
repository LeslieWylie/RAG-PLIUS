# 删除Milvus集合脚本

Write-Host "删除Milvus集合..." -ForegroundColor Yellow

# 从项目根目录运行
$originalLocation = Get-Location

try {
    # 确保在项目根目录
    if (Test-Path "RAG_PROJECT") {
        Set-Location $originalLocation
    }
    
    python -c "from pymilvus import MilvusClient; from RAG_PROJECT.utils.env_utils import MILVUS_URI, COLLECTION_NAME; client = MilvusClient(uri=MILVUS_URI); collections = client.list_collections(); client.drop_collection(COLLECTION_NAME) if COLLECTION_NAME in collections else None; print('集合已删除（如果存在）')"
    
    Write-Host "完成！" -ForegroundColor Green
} catch {
    Write-Host "错误: $_" -ForegroundColor Red
} finally {
    Set-Location $originalLocation
}

