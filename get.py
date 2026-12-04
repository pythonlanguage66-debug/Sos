import urllib.request
import sys

BASE_URL = "https://raw.githubusercontent.com/pythonlanguage66-debug/Sos/main/"

if len(sys.argv) < 2:
    print("Usage: python get.py practical1")
    sys.exit()

name = sys.argv[1]

if not name.endswith(".py"):
    name += ".py"

url = BASE_URL + name

try:
    urllib.request.urlretrieve(url, name)
    print("Downloaded:", name)
except Exception as e:
    print("Error:", e)
