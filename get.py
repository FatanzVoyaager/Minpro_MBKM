import requests
import time
from flask import Flask, jsonify, render_template
from threading import Thread
from tele import send_alert

app = Flask(__name__, template_folder='temp', static_folder='stat')

ZABBIX_URL = "http://localhost/zabbix/api_jsonrpc.php"
USER = "Admin"
PASS = "zabbix"

THRESHOLD_DELAY = 100    # ms
THRESHOLD_LOSS = 5       # %

def login():
    r = requests.post(ZABBIX_URL, json={
        "jsonrpc": "2.0",
        "method": "user.login",
        "params": {"user": USER, "password": PASS},
        "id": 1
    })
    return r.json()["result"]

def get_item(auth, host, key):
    r = requests.post(ZABBIX_URL, json={
        "jsonrpc": "2.0",
        "method": "item.get",
        "params": {"host": host, "search": {"key_": key}},
        "auth": auth,
        "id": 2
    })
    items = r.json().get("result")
    if items:
        return items[0]["itemid"]
    return None

def get_data(host, key):
    auth = login()
    item = get_item(auth, host, key)
    if not item:
        return []
    r = requests.post(ZABBIX_URL, json={
        "jsonrpc": "2.0",
        "method": "history.get",
        "params": {
            "history": 0,          # float
            "itemids": item,
            "sortfield": "clock",
            "sortorder": "DESC",
            "limit": 10
        },
        "auth": auth,
        "id": 3
    }).json()
    # Ambil value saja dan konversi ke float
    return [{"value": float(i["value"])} for i in r.get("result", [])]

@app.route("/")
def index():
    return render_template("web.html")

@app.route("/data/<host>")
def data(host):
    return {
        "delay": get_data(host, "net.delay"),
        "loss": get_data(host, "net.loss"),
        "rx": get_data(host, "net.rx"),
        "tx": get_data(host, "net.tx"),
        "alarm": get_data(host, "net.alarm")
    }

def monitor_alert():
    hosts = ["GI_Sawahan", "GITET_Krian"]
    while True:
        for host in hosts:
            delay_data = get_data(host, "net.delay")
            loss_data = get_data(host, "net.loss")
            if delay_data and float(delay_data[0]["value"]) > THRESHOLD_DELAY:
                send_alert(f"Delay tinggi di {host} : {delay_data[0]['value']} ms")
            if loss_data and float(loss_data[0]["value"]) > THRESHOLD_LOSS:
                send_alert(f"Packet loss tinggi di {host} : {loss_data[0]['value']} %")
        time.sleep(30)

Thread(target=monitor_alert, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
