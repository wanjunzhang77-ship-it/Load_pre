# config.py

# 光伏系统参数
PV_RATED_POWER_KW = 15.0          # 装机容量（kW）
TEMPERATURE_COEFFICIENT = -0.004  # 功率温度系数 (/°C)
SYSTEM_EFFICIENCY = 0.85          # 系统效率（逆变器+线损等）

# 地理位置
LOCATION = {
    "name": "Beijing",
    "latitude": 39.9042,
    "longitude": 116.4074
}

# 数据路径
RAW_DATA_DIR = "./data/raw"
PREDICTION_OUTPUT_DIR = "./data/predictions"

# API 参数
PAST_DAYS = 2
FORECAST_DAYS = 7