# pv_predictor.py

import pandas as pd
import numpy as np
from utils import setup_logger
from config import PV_RATED_POWER_KW, TEMPERATURE_COEFFICIENT, SYSTEM_EFFICIENCY

logger = setup_logger("PVPredictor")


def predict_pv_power(df_weather: pd.DataFrame) -> pd.DataFrame:
    """
    使用物理模型预测光伏功率（kW）
    """
    df = df_weather.copy()
    G = df['shortwave_radiation']      # W/m²
    T_air = df['temperature_2m']       # °C

    # 1. 估算组件温度
    T_cell = T_air + 0.028 * G

    # 2. 计算标称功率下的输出
    power_ratio = np.where(G > 0, G / 1000.0, 0.0)
    temp_factor = 1 + TEMPERATURE_COEFFICIENT * (T_cell - 25)
    pv_power = PV_RATED_POWER_KW * power_ratio * temp_factor

    # 3. 应用系统效率 & 非负约束
    pv_power = np.maximum(pv_power * SYSTEM_EFFICIENCY, 0.0)

    df['pv_power_kw'] = pv_power
    logger.info(f"完成光伏功率预测，最大出力: {pv_power.max():.2f} kW")
    return df[['time', 'shortwave_radiation', 'temperature_2m', 'cloudcover', 'pv_power_kw']]