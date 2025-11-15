# Ensure the checkpoints directory exists
$checkpointDir = "checkpoints"
if (!(Test-Path -Path $checkpointDir)) {
    New-Item -ItemType Directory -Path $checkpointDir | Out-Null
}

# Check if curl or Invoke-WebRequest is available
if (Get-Command curl -ErrorAction SilentlyContinue) {
    $useCurl = $true
    Write-Host "Using curl for downloads."
} elseif (Get-Command Invoke-WebRequest -ErrorAction SilentlyContinue) {
    $useCurl = $false
    Write-Host "Using Invoke-WebRequest for downloads."
} else {
    Write-Host "Please install curl or ensure PowerShell's Invoke-WebRequest is available."
    exit 1
}

# Base URLs
$HF_BASE_URL = "https://huggingface.co/wanglab/MedSAM2/resolve/main"
$ETA_BASE_URL = "https://huggingface.co/yunyangx/efficient-track-anything/resolve/main"
$SAM2_BASE_URL = "https://dl.fbaipublicfiles.com/segment_anything_2/092824"

# Model files
$MedSAM2Models = @(
    "MedSAM2_2411.pt",
    "MedSAM2_US_Heart.pt",
    "MedSAM2_MRI_LiverLesion.pt",
    "MedSAM2_CTLesion.pt",
    "MedSAM2_latest.pt"
)

$ETAModels = @(
    "efficienttam_s_512x512.pt",
    "efficienttam_ti_512x512.pt"
)

$SAM2Model = "sam2.1_hiera_tiny.pt"

# Function to download a file
function Download-File($url, $outputPath) {
    Write-Host "Downloading $outputPath..."
    try {
        if ($useCurl) {
            curl -L $url -o $outputPath
        } else {
            Invoke-WebRequest -Uri $url -OutFile $outputPath -UseBasicParsing
        }
    } catch {
        Write-Host "❌ Failed to download: $url"
        exit 1
    }
}

# Download MedSAM2 models
foreach ($model in $MedSAM2Models) {
    $url = "$HF_BASE_URL/$model"
    $outputPath = Join-Path $checkpointDir $model
    Download-File $url $outputPath
}

Write-Host "✅ All MedSAM2 model checkpoints downloaded successfully."

# Download Efficient Track Anything models
foreach ($model in $ETAModels) {
    $url = "$ETA_BASE_URL/$model"
    $outputPath = Join-Path $checkpointDir $model
    Download-File $url $outputPath
}

Write-Host "✅ Efficient Track Anything checkpoints downloaded successfully."

# Download SAM2 model
$sam2Url = "$SAM2_BASE_URL/$SAM2Model"
$sam2Path = Join-Path $checkpointDir $SAM2Model
Download-File $sam2Url $sam2Path

Write-Host "✅ SAM2 model checkpoint downloaded successfully."
Write-Host "🎉 All checkpoints saved to '$checkpointDir'."
