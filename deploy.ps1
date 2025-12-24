# RAG企业知识库项目部署脚本
# PowerShell部署脚本

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "RAG企业知识库项目部署脚本" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 检查Docker是否安装
Write-Host "[1/6] 检查Docker环境..." -ForegroundColor Yellow
try {
    $dockerVersion = docker --version
    Write-Host "✓ Docker已安装: $dockerVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Docker未安装，请先安装Docker Desktop" -ForegroundColor Red
    Write-Host "下载地址: https://www.docker.com/products/docker-desktop" -ForegroundColor Yellow
    exit 1
}

# 检查Docker是否运行
try {
    docker ps | Out-Null
    Write-Host "✓ Docker服务正在运行" -ForegroundColor Green
} catch {
    Write-Host "✗ Docker服务未运行，请启动Docker Desktop" -ForegroundColor Red
    exit 1
}

# 检查Python环境
Write-Host ""
Write-Host "[2/6] 检查Python环境..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version
    Write-Host "✓ Python已安装: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python未安装，请先安装Python 3.8+" -ForegroundColor Red
    exit 1
}

# 检查虚拟环境
Write-Host ""
Write-Host "[3/6] 检查虚拟环境..." -ForegroundColor Yellow
if (Test-Path ".venv") {
    Write-Host "✓ 虚拟环境已存在" -ForegroundColor Green
} else {
    Write-Host "创建虚拟环境..." -ForegroundColor Yellow
    python -m venv .venv
    Write-Host "✓ 虚拟环境创建成功" -ForegroundColor Green
}

# 激活虚拟环境并安装依赖
Write-Host ""
Write-Host "[4/6] 安装Python依赖..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
Write-Host "✓ 依赖安装完成" -ForegroundColor Green

# 检查.env文件
Write-Host ""
Write-Host "[5/6] 检查环境变量配置..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "✓ .env文件已存在" -ForegroundColor Green
} else {
    Write-Host "从env.example创建.env文件..." -ForegroundColor Yellow
    Copy-Item "env.example" ".env"
    Write-Host "✓ .env文件已创建" -ForegroundColor Green
    Write-Host "⚠ 请编辑.env文件，配置你的API密钥" -ForegroundColor Yellow
}

# 启动Milvus服务
Write-Host ""
Write-Host "[6/6] 启动Milvus数据库服务..." -ForegroundColor Yellow

# 检查Milvus是否已经在运行
$milvusRunning = docker ps --filter "name=milvus-standalone" --format "{{.Names}}" | Select-String "milvus-standalone"
if ($milvusRunning) {
    Write-Host "✓ Milvus服务已在运行" -ForegroundColor Green
} else {
    # 清理可能存在的旧容器
    Write-Host "清理旧容器（如果存在）..." -ForegroundColor Yellow
    docker-compose down 2>&1 | Out-Null
    docker rm -f milvus-standalone milvus-etcd milvus-minio 2>&1 | Out-Null
    
    Write-Host "启动Milvus服务（这可能需要几分钟）..." -ForegroundColor Yellow
    docker-compose up -d
    
    Write-Host "等待Milvus服务就绪..." -ForegroundColor Yellow
    $maxAttempts = 30
    $attempt = 0
    $ready = $false
    
    while ($attempt -lt $maxAttempts -and -not $ready) {
        Start-Sleep -Seconds 5
        try {
            $response = Invoke-WebRequest -Uri "http://localhost:9091/healthz" -TimeoutSec 2 -ErrorAction SilentlyContinue
            if ($response.StatusCode -eq 200) {
                $ready = $true
                Write-Host "✓ Milvus服务已就绪" -ForegroundColor Green
            }
        } catch {
            $attempt++
            Write-Host "等待中... ($attempt/$maxAttempts)" -ForegroundColor Gray
        }
    }
    
    if (-not $ready) {
        Write-Host "⚠ Milvus服务启动可能未完成，请稍后手动检查" -ForegroundColor Yellow
        Write-Host "检查命令: docker-compose ps" -ForegroundColor Gray
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "部署完成！" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "下一步操作：" -ForegroundColor Yellow
Write-Host "1. 编辑 .env 文件，配置你的API密钥" -ForegroundColor White
Write-Host "2. 构建知识库（可选）：" -ForegroundColor White
Write-Host "   python -m RAG_PROJECT.documents.write_milvus" -ForegroundColor Gray
Write-Host "3. 运行RAG工作流：" -ForegroundColor White
Write-Host "   python -m RAG_PROJECT.graph.graph1" -ForegroundColor Gray
Write-Host "   或" -ForegroundColor Gray
Write-Host "   python -m RAG_PROJECT.graph2.graph_2" -ForegroundColor Gray
Write-Host ""
Write-Host "查看Milvus状态：" -ForegroundColor Yellow
Write-Host "   docker-compose ps" -ForegroundColor Gray
Write-Host ""
Write-Host "停止Milvus服务：" -ForegroundColor Yellow
Write-Host "   docker-compose down" -ForegroundColor Gray
Write-Host ""

