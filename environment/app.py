from fastapi import FastAPI
import logging
from config import LOG_FILE

app = FastAPI()

logging.basicConfig(filename=LOG_FILE, level=logging.INFO)

@app.get("/health")
def health():
    data = {"status": "ok"}
    
    # Intentional bug
    return data["message"]
