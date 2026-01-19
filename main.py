# main.py

from datetime import datetime
import pandas as pd
from config import (
    LOCATION,
    PAST_DAYS,
    FORECAST_DAYS,
    PREDICTION_OUTPUT_DIR
)
from api_weather import fetch_weather_data, save_weather_to_csv
from pv_pre import predict_pv_power
from utils import ensure_dir_exists

def main():
    print("🚀 启动光伏功率预测流程...\n")

    # 1. 获取天气数据
    df_weather = fetch_weather_data(
        lat=LOCATION["latitude"],
        lon=LOCATION["longitude"],
        past_days=PAST_DAYS,
        forecast_days=FORECAST_DAYS
    )

    # 2. 保存原始气象数据
    weather_file = save_weather_to_csv(df_weather, LOCATION["name"])

    # 3. 预测光伏功率
    df_pred = predict_pv_power(df_weather)

    # 4. 保存预测结果
    ensure_dir_exists(PREDICTION_OUTPUT_DIR)
    pred_filename = f"pv_prediction_{datetime.now().strftime('%Y%m%d_%H%M')}.csv"
    pred_path = f"{PREDICTION_OUTPUT_DIR}/{pred_filename}"
    df_pred.to_csv(pred_path, index=False)
    print(f"\n✅ 预测完成！结果已保存至:\n{pred_path}")

    # 5. 打印未来24小时预测摘要
    future_24h = df_pred[df_pred['time'] >= pd.Timestamp.now()].head(24)
    print("\n📈 未来24小时光伏功率预测（kW）:")
    print(future_24h[['time', 'pv_power_kw']].to_string(index=False))

if __name__ == "__main__":
    main()