# 修复Docker容器冲突问题的脚本

Write-Host "修复Milvus容器冲突..." -ForegroundColor Cyan

# 停止并删除所有Milvus相关容器
Write-Host "停止并删除旧容器..." -ForegroundColor Yellow
docker-compose down 2>&1 | Out-Null
docker rm -f milvus-standalone milvus-etcd milvus-minio 2>&1 | Out-Null

Write-Host "重新启动服务..." -ForegroundColor Yellow
docker-compose up -d

Write-Host "等待服务启动..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

Write-Host ""
Write-Host "服务状态:" -ForegroundColor Cyan
docker-compose ps

Write-Host ""
Write-Host "修复完成！" -ForegroundColor Green

