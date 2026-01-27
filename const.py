MONITOR_REGIONS = [
    (220, 1280, 50, 50),  # table0_red
    (350, 1280, 50, 50),  # table0_blue
    (740, 1280, 50, 50),  # table1_red
    (877, 1280, 50, 50),  # table1_blue
    (220, 1850, 50, 50),  # table2_red
    (355, 1850, 50, 50),  # table2_blue
    (740, 1850, 50, 50),  # table3_red
    (880, 1850, 50, 50),  # table3_blue
    ]
MONITOR_REGIONS_QUART = [
    (220, 1280, 175, 50),  # table0
    (740, 1280, 175, 50),  # table1
    (220, 1850, 175, 50),  # table2
    (740, 1850, 175, 50),  # table3
    ]
from pathlib import Path

# 获取当前脚本所在目录，并向上追溯至项目根目录
BASE_DIR = Path(__file__).resolve().parent  # 假设脚本在项目子目录中
