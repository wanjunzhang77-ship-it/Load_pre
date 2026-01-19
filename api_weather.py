# weather_fetcher.py

import requests
import pandas as pd
from datetime import datetime
from utils import setup_logger, retry_with_backoff, ensure_dir_exists
from config import RAW_DATA_DIR

logger = setup_logger("WeatherFetcher")


def fetch_weather_data(lat: float, lon: float, past_days: int, forecast_days: int) -> pd.DataFrame:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": [
            "temperature_2m",
            "cloudcover",
            "direct_radiation",
            "diffuse_radiation",
            "shortwave_radiation"
        ],
        "timezone": "auto",
        "past_days": past_days,
        "forecast_days": forecast_days
    }

    def _request():
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        hourly = data["hourly"]
        df = pd.DataFrame({
            "time": hourly["time"],
            "temperature_2m": hourly["temperature_2m"],
            "cloudcover": hourly["cloudcover"],
            "direct_radiation": hourly["direct_radiation"],
            "diffuse_radiation": hourly["diffuse_radiation"],
            "shortwave_radiation": hourly["shortwave_radiation"],
        })
        df["time"] = pd.to_datetime(df["time"])
        return df

    df = retry_with_backoff(_request, max_retries=3, base_delay=1.0, logger=logger)
    logger.info(f"成功获取 {len(df)} 条气象记录")
    return df


def save_weather_to_csv(df: pd.DataFrame, location_name: str) -> str:
    ensure_dir_exists(RAW_DATA_DIR)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    filename = f"weather_{timestamp}.csv"
    filepath = f"{RAW_DATA_DIR}/{filename}"
    df.to_csv(filepath, index=False)
    logger.info(f"气象数据已保存: {filepath}")
    return filepath