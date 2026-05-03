import requests
import time
import json
import os

# ТВОИ ДАННЫЕ
BOT_TOKEN = "8675777395:AAHwFa0W9gaAXldxWlRXxvhZECXh5iWGc4M"
CHAT_ID = "8283789616"
PLAYER = "kasuir"
GAME = "murder"
CHECK_INTERVAL = 120
stats_file = "stats.json"

def load_stats():
    if os.path.exists(stats_file):
        with open(stats_file, 'r') as f:
            return json.load(f)
    return {"wins": 0, "kills": 0}

def save_stats(stats):
    with open(stats_file, 'w') as f:
        json.dump(stats, f)

def get_stats():
    try:
        url = f"https://api.hivemc.com/v1/player/{PLAYER}/{GAME}"
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            data = r.json()
            return {
                "wins": data.get("wins", 0),
                "kills": data.get("kills", 0)
            }
        else:
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": text}
    r = requests.post(url, data=data)
    print(f"Sent: {text} | Status: {r.status_code}")

# Запуск
send_message(f"Бот запущен! Отслеживаю {PLAYER} в Murder Mystery")
old = load_stats()

while True:
    new = get_stats()
    print(f"Checking {PLAYER}... Wins: {new['wins'] if new else 'N/A'}")
    
    if new:
        if new["wins"] > old["wins"]:
            dif = new["wins"] - old["wins"]
            send_message(f"🔪 {PLAYER} победил в Murder Mystery! (+{dif})\nВсего побед: {new['wins']}")
        
        if new["kills"] > old["kills"]:
            dif = new["kills"] - old["kills"]
            send_message(f"⚔️ {PLAYER} сделал убийство! (+{dif})\nВсего убийств: {new['kills']}")
        
        # Обновляем статы только если есть изменения
        if new["wins"] != old["wins"] or new["kills"] != old["kills"]:
            old = new
            save_stats(old)
            
    time.sleep(CHECK_INTERVAL)
