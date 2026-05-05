import requests
from loguru import logger

if __name__ == "__main__":
    # url = "http://localhost:8000/v1/tasks/video/"
    url = "http://localhost:8000/v1/tasks/"

    message = {
        # "prompt": "Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage.",
        # "negative_prompt": "镜头晃动，色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，多余的手指，画得不好的手部，画得不好的脸部，畸形的，毁容的，形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走",
        # "image_path": "",
        "seed": 42,
        "save_result_path": "./cat_boxing_seed42.mp4",

        "prompt": "一个人讲话，基本不动",
        "negative_prompt": "镜头晃动，色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，多余的手指，画得不好的手部，画得不好的脸部，畸形的，毁容的，形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走",
        "image_path": "/mnt/bn/ai-interact-hl/users/luoshujie/workspace/aigc_agent/outputs/test_high_fidelity_avatar_q1_v2_update_prompt_random_idle/case0/fl_frames/idle_3_4.77_5.08_last_frame_20260318000246.jpg",
        "last_frame_path": "/mnt/bn/ai-interact-hl/users/luoshujie/workspace/aigc_agent/outputs/test_high_fidelity_avatar_q1_v2_update_prompt_random_idle/case0/fl_frames/case1_1.04_11.83_first_frame_20260318000233.jpg",

    }

    logger.info(f"message: {message}")

    response = requests.post(url, json=message)

    logger.info(f"response: {response.json()}")
