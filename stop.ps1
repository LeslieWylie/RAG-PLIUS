# 停止服务脚本

Write-Host "停止Milvus服务..." -ForegroundColor Yellow
docker-compose down
Write-Host "✓ Milvus服务已停止" -ForegroundColor Green

