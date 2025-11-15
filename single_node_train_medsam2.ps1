# Activate conda env (IMPORTANT)
conda activate medsam2

# Set CUDA path
$env:PATH = "C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v11.0\bin;" + $env:PATH
$env:USE_LIBUV = "0"

# Define variables
$config = "configs/sam2.1_hiera_tiny512_FLARE_RECIST.yaml"
$output_path = "./exp_log/MedSAM2_FLARE25_RECIST"

# Set CUDA visible devices
$env:CUDA_VISIBLE_DEVICES = "0"

# Run the training script
python training/train.py `
    -c $config `
    --output-path $output_path `
    --use-cluster 0 `
    --num-gpus 1 `
    --num-nodes 1 
    # --master-addr $MASTER_ADDR
    # --main-port $MASTER_PORT

Write-Host "training done"
