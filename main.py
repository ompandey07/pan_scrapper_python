from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import requests
from bs4 import BeautifulSoup
import time

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

BASE = "https://ird.gov.np"
GUI_PATH = "/pan-search"
API_PATH = "/statstics/getPanSearch"


def get_csrf_and_cookies(session):
    resp = session.get(BASE + GUI_PATH, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    token_input = soup.find("input", {"name": "_token"})
    token = token_input["value"] if token_input else None
    return token


def lookup_pan(pan: str, session=None):
    if session is None:
        session = requests.Session()
        session.headers.update({
            "User-Agent": "Mozilla/5.0"
        })

    token = get_csrf_and_cookies(session)
    if not token:
        return None

    payload = {
        "_token": token,
        "captcha": "",
        "pan": pan
    }

    url = BASE + API_PATH
    for attempt in range(1, 4):
        r = session.post(url, json=payload, timeout=15)
        if r.status_code == 200:
            try:
                data = r.json()
                if data not in (0, "0", None, []):
                    return data
            except:
                return None
        time.sleep(1)
    return None


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/search")
def search(request: Request, pan: str = Form(...)):
    result = lookup_pan(pan)
    return templates.TemplateResponse("result.html", {"request": request, "data": result, "pan": pan})
