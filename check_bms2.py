import requests
import time

# --- CONFIG ---
EVENT_CODE = "ET00436677"      # Demon Slayer event code
DATE_CODE = "20250915"         # 15 September
CITY = "GUW"                   # Guwahati region code
LAT, LON = "26.144435", "91.733179"

# --- Telegram setup ---
TELEGRAM_BOT_TOKEN = "8471996426:AAHPXeDSGGpEvHu3pY96Utwd3_dUkg_DcmA"
TELEGRAM_CHAT_ID = "6969019602"

# --- BookMyShow API ---
BMS_URL = "https://in.bookmyshow.com/api/movies-data/v4/showtimes-by-event/primary-dynamic"

HEADERS = {
    "x-app-code": "WEB",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Referer": f"https://in.bookmyshow.com/movies/guwahati/demon-slayer-kimetsu-no-yaiba-the-movie-infinity-castle/buytickets/{EVENT_CODE}/{DATE_CODE}",
    "x-member-id": "271404690",
    "x-location-selection": "manual",
    "x-region-code": CITY
}

PARAMS = {
    "eventCode": EVENT_CODE,
    "dateCode": DATE_CODE,
    "isDesktop": "true",
    "regionCode": CITY,
    "xLocationShared": "false",
    "memberId": "271404690",
    "lat": LAT,
    "lon": LON
}

# --- Telegram function ---
def send_telegram(message: str):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {"chat_id": TELEGRAM_CHAT_ID, "text": message}
    try:
        response = requests.post(url, data=data)
        if response.status_code == 200:
            print("✅ Telegram message sent!")
        else:
            print("⚠️ Failed to send message:", response.text)
    except Exception as e:
        print("❌ Error sending Telegram message:", e)

# --- Check tickets ---
def check_tickets():
    try:
        r = requests.get(BMS_URL, headers=HEADERS, params=PARAMS)
        if r.status_code == 200:
            data = r.json()
            if data.get("showtimes"):
                msg = f"🎟 Tickets are AVAILABLE for 15 September!"
                print(msg)
                send_telegram(msg)
                return True  # tickets found
            else:
                print("Tickets not available yet.")
                return False
        else:
            print("Error:", r.status_code)
            return False
    except Exception as e:
        print("Exception:", e)
        return False

# --- Run every 3 minutes until tickets are found ---
if __name__ == "__main__":
    tickets_found = False
    while not tickets_found:
        tickets_found = check_tickets()
        if not tickets_found:
            print("Waiting 3 minutes before next check...")
            time.sleep(180)  # wait 3 minutes
