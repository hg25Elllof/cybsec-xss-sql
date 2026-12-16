from flask import Flask, request, render_template
from routes.xss1 import xss1_blueprint
from routes.xss1_private import xss1_blueprint_private
from flask_apscheduler import APScheduler
import threading
from math import ceil
from dotenv import load_dotenv

LEAKY_BUCKET_LEAK_INTERVAL = 5
LEAKY_BUCKET_LEAK_AMOUNT = 2
LEAKY_BUCKET_FILL_AMOUNT = 1
LEAKY_BUCKET_MAX = 15
LEAKY_BUCKET_THRESHOLD = 10
LEAKY_BUCKET_MIN = 0

requests_by_ip_address = {}

print("This ran at some point")

load_dotenv()
app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 10000

scheduler = APScheduler()
scheduler.init_app(app)
scheduler.start()

app.register_blueprint(xss1_blueprint)
app.register_blueprint(xss1_blueprint_private)

@app.get("/")
def index_page():
    return render_template("index.html")

@scheduler.task("interval", id="leak_bucket", seconds=3)
def leak_bucket():
    # Fick en weird bugg
    # RuntimeError: dictionary changed size during iteration
    # So yeah
    
    for key, value in requests_by_ip_address.copy().items():
        value -= LEAKY_BUCKET_LEAK_AMOUNT
        if value <= LEAKY_BUCKET_MIN:
            del requests_by_ip_address[key]
            continue
        
        requests_by_ip_address[key] = value

    # print(requests_by_ip_address)

@app.before_request
def handle_bucket():
    requesting_ip = request.remote_addr

    current_bucket_amount = requests_by_ip_address[requesting_ip] if requesting_ip in requests_by_ip_address else 0
    new_bucket_amount = min(current_bucket_amount + LEAKY_BUCKET_FILL_AMOUNT, LEAKY_BUCKET_MAX)
    requests_by_ip_address[requesting_ip] = new_bucket_amount
    
    if new_bucket_amount > LEAKY_BUCKET_THRESHOLD:
        return f"You have sent too many requests. Wait {ceil((new_bucket_amount - LEAKY_BUCKET_THRESHOLD) / LEAKY_BUCKET_LEAK_AMOUNT) * LEAKY_BUCKET_LEAK_INTERVAL} seconds.", 429
    
@app.before_request
def deny_lengthy():
    # for form_value in request.form.values():
        # print(form_value, len(form_value))
        # if len(form_value) > 10_000:
    if request.content_length is not None and request.content_length > 10000:
        return render_template("comment-too-large.html"), 413