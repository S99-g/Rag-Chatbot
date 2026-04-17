# Tesseract OCR Setup Script for Windows
# Run this script as Administrator

Write-Host "🔧 Setting up Tesseract OCR for Multi-lingual RAG Pipeline" -ForegroundColor Green
Write-Host "=" * 60

# Check if running as Administrator
if (-NOT ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")) {
    Write-Host "❌ This script requires Administrator privileges. Please run as Administrator." -ForegroundColor Red
    exit 1
}

# Tesseract installation path
$tesseractPath = "C:\Program Files\Tesseract-OCR"
$tessdataPath = "$tesseractPath\tessdata"

# Check if Tesseract is already installed
if (Test-Path "$tesseractPath\tesseract.exe") {
    Write-Host "✅ Tesseract is already installed at: $tesseractPath" -ForegroundColor Green
} else {
    Write-Host "❌ Tesseract not found at: $tesseractPath" -ForegroundColor Red
    Write-Host "📥 Please download and install Tesseract from:" -ForegroundColor Yellow
    Write-Host "   https://github.com/UB-Mannheim/tesseract/wiki" -ForegroundColor Cyan
    Write-Host "   Make sure to check 'Additional language data (download)' during installation" -ForegroundColor Yellow
    exit 1
}

# Create tessdata directory if it doesn't exist
if (-not (Test-Path $tessdataPath)) {
    New-Item -ItemType Directory -Path $tessdataPath -Force
    Write-Host "📁 Created tessdata directory: $tessdataPath" -ForegroundColor Green
}

# Download language training data
Write-Host "🌐 Downloading language training data..." -ForegroundColor Yellow

$languages = @{
    "hin" = "https://github.com/tesseract-ocr/tessdata/raw/main/hin.traineddata"
    "tam" = "https://github.com/tesseract-ocr/tessdata/raw/main/tam.traineddata"
    "guj" = "https://github.com/tesseract-ocr/tessdata/raw/main/guj.traineddata"
}

foreach ($lang in $languages.Keys) {
    $url = $languages[$lang]
    $outputFile = "$tessdataPath\$lang.traineddata"
    
    if (Test-Path $outputFile) {
        Write-Host "   ✅ $lang.traineddata already exists" -ForegroundColor Green
    } else {
        try {
            Write-Host "   📥 Downloading $lang.traineddata..." -ForegroundColor Yellow
            Invoke-WebRequest -Uri $url -OutFile $outputFile -UseBasicParsing
            Write-Host "   ✅ Downloaded $lang.traineddata" -ForegroundColor Green
        } catch {
            Write-Host "   ❌ Failed to download $lang.traineddata: $($_.Exception.Message)" -ForegroundColor Red
        }
    }
}

# Test Tesseract installation
Write-Host "🧪 Testing Tesseract installation..." -ForegroundColor Yellow

try {
    $version = & "$tesseractPath\tesseract.exe" --version
    Write-Host "✅ Tesseract version: $($version[0])" -ForegroundColor Green
    
    $langs = & "$tesseractPath\tesseract.exe" --list-langs
    Write-Host "✅ Available languages:" -ForegroundColor Green
    foreach ($lang in $langs) {
        Write-Host "   - $lang" -ForegroundColor Cyan
    }
    
    # Check if required languages are available
    $requiredLangs = @("eng", "hin", "tam", "guj")
    $missingLangs = @()
    
    foreach ($lang in $requiredLangs) {
        if ($langs -notcontains $lang) {
            $missingLangs += $lang
        }
    }
    
    if ($missingLangs.Count -eq 0) {
        Write-Host "🎉 All required languages are available!" -ForegroundColor Green
    } else {
        Write-Host "⚠️  Missing languages: $($missingLangs -join ', ')" -ForegroundColor Yellow
    }
    
} catch {
    Write-Host "❌ Tesseract test failed: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

# Update .env file
Write-Host "📝 Updating .env file..." -ForegroundColor Yellow

$envFile = ".env"
if (Test-Path $envFile) {
    Write-Host "   ✅ .env file exists" -ForegroundColor Green
} else {
    if (Test-Path "config_example.env") {
        Copy-Item "config_example.env" $envFile
        Write-Host "   📄 Created .env from config_example.env" -ForegroundColor Green
    } else {
        Write-Host "   ⚠️  No .env file found. Please create one manually." -ForegroundColor Yellow
    }
}

# Update Tesseract path in .env
if (Test-Path $envFile) {
    $envContent = Get-Content $envFile
    $updated = $false
    
    for ($i = 0; $i -lt $envContent.Length; $i++) {
        if ($envContent[$i] -match "^TESSERACT_PATH=") {
            $envContent[$i] = "TESSERACT_PATH=$tesseractPath\tesseract.exe"
            $updated = $true
            break
        }
    }
    
    if (-not $updated) {
        $envContent += "TESSERACT_PATH=$tesseractPath\tesseract.exe"
    }
    
    $envContent | Set-Content $envFile
    Write-Host "   ✅ Updated TESSERACT_PATH in .env file" -ForegroundColor Green
}

Write-Host "🎉 Tesseract setup completed successfully!" -ForegroundColor Green
Write-Host "🚀 You can now start the RAG pipeline server with: python start_server.py" -ForegroundColor Cyan
