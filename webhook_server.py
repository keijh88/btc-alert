from flask import Flask, request
import requests
import os

app = Flask(__name__)

# ============================================================
# 설정값 (Railway 환경변수로 관리)
# ============================================================
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "여기에_봇토큰_입력")
CHAT_ID        = os.environ.get("CHAT_ID", "7334046099")

# ============================================================
# 텔레그램 메시지 전송 함수
# ============================================================
def send_telegram(message: str):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        res = requests.post(url, json=payload, timeout=10)
        return res.json()
    except Exception as e:
        print(f"텔레그램 전송 오류: {e}")
        return None

# ============================================================
# 트레이딩뷰 웹훅 수신 엔드포인트
# ============================================================
@app.route("/webhook", methods=["POST"])
def webhook():
    try:
        # 트레이딩뷰에서 텍스트로 전송
        data = request.get_data(as_text=True)
        print(f"수신된 데이터: {data}")

        # 텔레그램으로 전달
        send_telegram(data)
        return "OK", 200

    except Exception as e:
        print(f"웹훅 처리 오류: {e}")
        return "Error", 500

# ============================================================
# 서버 상태 확인용
# ============================================================
@app.route("/", methods=["GET"])
def health_check():
    return "BTC Alert Server Running ✅", 200

# ============================================================
# 서버 실행
# ============================================================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

web: gunicorn webhook_server:app

flask==3.0.3
requests==2.31.0
gunicorn==21.2.0
