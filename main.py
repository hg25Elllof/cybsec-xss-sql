from flask import Flask, request
from routes.xss1 import xss1_blueprint
from routes.xss1_private import xss1_blueprint_private
import threading

LEAKY_BUCKET_LEAK_INTERVAL = 60
LEAKY_BUCKET_LEAK_AMOUNT = 3
LEAKY_BUCKET_FILL_AMOUNT = 1
LEAKY_BUCKET_MAX = 10
LEAKY_BUCKET_MIN = 0

requests_by_ip_address = {}

print("This ran at some point")

def tick_leaky_bucket():
    
    for key, value in requests_by_ip_address.items():
        value -= 1
        if value <= LEAKY_BUTTON_MIN:
            del requests_by_ip_address[key]
            continue
        
        requests_by_ip_address[key] = value
        
    threading.Timer(LEAKY_BUCKET_LEAK_AMOUNT, tick_leaky_bucket)


app = Flask(__name__)

app.register_blueprint(xss1_blueprint)
app.register_blueprint(xss1_blueprint_private)

@app.before_request
def preprocess_request():
    print(request.remote_addr)