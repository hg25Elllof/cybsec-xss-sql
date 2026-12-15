import requests
from dotenv import load_dotenv
from os import getenv

load_dotenv()

requests.post("http://localhost:5000/xss1/clear", {"KEY": getenv("RESET_KEY")})