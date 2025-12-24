# 快速启动脚本
# 用于启动Milvus和运行RAG应用

Write-Host "启动RAG企业知识库..." -ForegroundColor Cyan

# 激活虚拟环境
if (Test-Path ".venv") {
    & .\.venv\Scripts\Activate.ps1
} else {
    Write-Host "错误: 虚拟环境不存在，请先运行 deploy.ps1" -ForegroundColor Red
    exit 1
}

# 检查Milvus是否运行
$milvusRunning = docker ps --filter "name=milvus-standalone" --format "{{.Names}}" | Select-String "milvus-standalone"
if (-not $milvusRunning) {
    Write-Host "启动Milvus服务..." -ForegroundColor Yellow
    docker-compose up -d
    Write-Host "等待Milvus就绪..." -ForegroundColor Yellow
    Start-Sleep -Seconds 10
}

Write-Host ""
Write-Host "选择要运行的工作流：" -ForegroundColor Yellow
Write-Host "1. 第一版工作流（graph1）" -ForegroundColor White
Write-Host "2. 第二版工作流（graph2）" -ForegroundColor White
Write-Host "3. Agent形式RAG" -ForegroundColor White
Write-Host "4. 退出" -ForegroundColor White
Write-Host ""

$choice = Read-Host "请输入选项 (1-4)"

switch ($choice) {
    "1" {
        Write-Host "启动第一版工作流..." -ForegroundColor Green
        python -m RAG_PROJECT.graph.graph1
    }
    "2" {
        Write-Host "启动第二版工作流..." -ForegroundColor Green
        python -m RAG_PROJECT.graph2.graph_2
    }
    "3" {
        Write-Host "启动Agent形式RAG..." -ForegroundColor Green
        python -c "from RAG_PROJECT.agent.rag_agent import *; print('请查看 RAG_PROJECT/agent/rag_agent.py 了解使用方法')"
    }
    "4" {
        Write-Host "退出" -ForegroundColor Gray
        exit 0
    }
    default {
        Write-Host "无效选项" -ForegroundColor Red
    }
}

