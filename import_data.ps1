# 导入知识库数据脚本
# 解决模块导入路径问题

Write-Host "开始导入知识库数据..." -ForegroundColor Cyan

# 激活虚拟环境
if (Test-Path ".venv") {
    & .\.venv\Scripts\Activate.ps1
} else {
    Write-Host "错误: 虚拟环境不存在" -ForegroundColor Red
    exit 1
}

# 切换到RAG_PROJECT目录运行
Write-Host "切换到RAG_PROJECT目录..." -ForegroundColor Yellow
Set-Location RAG_PROJECT

# 设置Python路径
$env:PYTHONPATH = (Get-Location).Path

# 运行导入脚本
Write-Host "开始导入数据..." -ForegroundColor Green
python -m documents.write_milvus

# 返回原目录
Set-Location ..

Write-Host "导入完成！" -ForegroundColor Green

