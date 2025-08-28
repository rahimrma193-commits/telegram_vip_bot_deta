import os
import json
import requests
from flask import Flask, request, jsonify, render_template
from bot_logic import build_bot
from storage import Storage

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "0") or 0)
VIP_INVITE_LINK = os.environ.get("VIP_INVITE_LINK", "")
ADMIN_SECRET = os.environ.get("ADMIN_SECRET", "changeme")  # simple guard for /init

if not BOT_TOKEN:
    raise RuntimeError("Missing BOT_TOKEN environment variable")

app = Flask(__name__, template_folder="dashboard/templates", static_folder="dashboard/static")
storage = Storage(os.environ.get("PAYMENTS_FILE", "payments.json"))
bot = build_bot(BOT_TOKEN, ADMIN_ID, VIP_INVITE_LINK, storage)

@app.get("/")
def root_health():
    return "OK", 200

@app.get("/dashboard")
def dashboard():
    return render_template("index.html")

@app.get("/api/payments")
def api_payments():
    return jsonify(storage.read_all())

@app.post(f"/webhook/<token>")
def webhook(token):
    if token != BOT_TOKEN:
        return "forbidden", 403
    try:
        update = request.get_data().decode("utf-8")
        from telebot.types import Update
        bot.process_new_updates([Update.de_json(update)])
        return "ok", 200
    except Exception as e:
        return str(e), 200

@app.get("/init")
def init_webhook():
    secret = request.args.get("secret", "")
    base_url = request.args.get("base", "")
    if secret != ADMIN_SECRET or not base_url:
        return jsonify({"ok": False, "error": "invalid params"}), 400
    url = f"{base_url.rstrip('/')}/webhook/{BOT_TOKEN}"
    r = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook", params={"url": url}, timeout=10)
    try:
        data = r.json()
    except Exception:
        data = {"ok": False, "status_code": r.status_code, "text": r.text}
    return jsonify({"requested": url, "telegram": data})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
