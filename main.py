import html
from typing import Annotated
from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

messageinfo = "Sample, Message Server - Welcome To the CWC Kids Messenger Website, and please format your message like this: Your Name - Your Message<br>"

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
    messageinfo += html.escape(item.Message) + "<br>"
    return {"status": "sent"}

@app.get("/fetch/")
async def download_file():
    return {"message": messageinfo}
