import html
from typing import Annotated
from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

messageinfo = "Sample, Message Server - Welcome To the CWC Kids Messenger Website<br>"

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_headers=["*"],
    allow_methods=["*"],
    allow_credentials=False
)

class Item(BaseModel):
    Title: str
    Message: str

@app.post("/send/")
async def send_message(item: Item):
    global messageinfo
    # Escape user input BEFORE adding your own <br> tag
    safe_message = html.escape(item.Message)
    messageinfo += f"{safe_message} <br>"
    return {"status": "sent"}

@app.get("/fetch/")
async def download_file():
    return {"message": messageinfo}
