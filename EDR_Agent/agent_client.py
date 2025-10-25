import json
import os
import platform
import datetime
import time
import psutil  # pip install psutil
import requests

CONFIG_PATH = "config.json"
LOG_PATH = "logs/agent_error.log"

# Load config (기존 코드 대체)
with open(CONFIG_PATH, "r", encoding="utf-8-sig") as f:
    config = json.load(f)


SERVER_URL = config["server_url"]
API_KEY = config["api_key"]
INTERVAL = config.get("interval_sec", 10)

os.makedirs("logs", exist_ok=True)

def collect_event():
    """현재 실행 중인 프로세스 중 하나를 샘플로 수집"""
    try:
        processes = [p.info for p in psutil.process_iter(attrs=['pid', 'name', 'username'])]
        proc = processes[0] if processes else {"pid": 0, "name": "idle", "username": "unknown"}
        event = {
            "agent_hostname": platform.node(),
            "agent_os": platform.system(),
            "event_type": "process",
            "severity": "medium",
            "ts": datetime.datetime.utcnow().isoformat() + "Z",
            "user": proc.get("username"),
            "process": proc.get("name")
        }
        return {"events": [event]}
    except Exception as e:
        log_error(f"Error collecting event: {e}")
        return None

def send_event(event_data):
    """서버로 이벤트 전송"""
    try:
        headers = {
            "X-API-Key": API_KEY,
            "Content-Type": "application/json"
        }
        response = requests.post(SERVER_URL, headers=headers, json=event_data, timeout=5)
        print(f"[{datetime.datetime.now()}] Sent event → {response.status_code}")
        print(response.text)
    except Exception as e:
        log_error(f"Error sending event: {e}")

def log_error(message):
    """에러를 로컬 파일로 저장"""
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.datetime.now()}] {message}\n")

if __name__ == "__main__":
    print("🛰️  EDR Agent started.")
    while True:
        event = collect_event()
        if event:
            send_event(event)
        time.sleep(INTERVAL)
