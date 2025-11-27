import time
import os
import requests
import urllib3
from libs import TA_Handler, Interval

# Matikan warning SSL
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")

def tampilkan_data(summary: dict, pair: str):
    print(f"=== {pair} - 5 Menit ===")
    print(f"Rekomendasi : {summary.get('RECOMMENDATION', 'N/A')}")
    print(f"Buy         : {summary.get('BUY', 0)}")
    print(f"Sell        : {summary.get('SELL', 0)}")
    print(f"Netral      : {summary.get('NEUTRAL', 0)}")

def kirim_data(summary: dict, pair: str):
    try:
        url = "https://tascen.site/api/trade/signal"
        payload = {
            "body": {
                "pair": pair,
                "recomendation": summary.get("RECOMMENDATION", "N/A"),
                "buy": summary.get("BUY", 0),
                "sell": summary.get("SELL", 0),
                "neutral": summary.get("NEUTRAL", 0),
            }
        }

        response = requests.post(
            url,
            json=payload,
            timeout=10,
            verify=False
        )

        print(f"[INFO] Data terkirim ke server: {response.status_code}")
        print("[DEBUG] Response:", response.text)

    except Exception as e:
        print(f"[ERROR] Gagal kirim data: {e}")

def main():
    pair = "ENAUSDT"

    handler = TA_Handler(
        symbol=pair,
        exchange="BINANCE",
        screener="crypto",
        interval=Interval.INTERVAL_5_MINUTES  # ⬅️ diubah ke 5 menit
    )

    while True:
        try:
            analysis = handler.get_analysis()
            summary = getattr(analysis, "summary", {}) or {}

            clear_terminal()
            tampilkan_data(summary, pair)
            kirim_data(summary, pair)

        except Exception as e:
            print(f"[ERROR] Gagal mengambil data: {e}")

        time.sleep(300)

if __name__ == "__main__":
    main()
