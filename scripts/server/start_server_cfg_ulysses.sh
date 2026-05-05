#!/bin/bash

# set path firstly
lightx2v_path=/mnt/bn/ai-interact-hl/users/luoshujie/workspace/LightX2V
model_path=/mnt/bn/ai-interact-hl/video_gen_modelhub/Wan2.2-I2V-A14B


export CUDA_VISIBLE_DEVICES=0,1,2,3,4,5,6,7

# set environment variables
source ${lightx2v_path}/scripts/base/base.sh

# Start API server with distributed inference service
torchrun --nproc_per_node=8 -m lightx2v.server \
--model_cls wan2.2_moe_distill \
--task flf2v \
--model_path $model_path \
--config_json ${lightx2v_path}/configs/distill/wan22/wan_moe_i2v_distill_model_4step_cfg_ulysses.json \
--host 0.0.0.0 \
--port 8000

echo "Service stopped"
