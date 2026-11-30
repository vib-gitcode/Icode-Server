from typing import Annotated
from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.openapi.docs import get_swagger_ui_html, get_redoc_html
from pydantic import BaseModel
messageinfo = ""


app = FastAPI(docs_url=None, redoc_url=None)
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
async def send_message(item:Item):
    global messageinfo
    messageinfo += item.Message+" <br>"

@app.get("/fetch/")
async def download_file():
   return {"message": messageinfo}

@app.get("/docs", response_class=HTMLResponse, include_in_schema=False)
async def custom_swagger_ui_html():
    html = get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Swagger UI",
        oauth2_redirect_url=app.swagger_ui_oauth2_redirect_url,
        swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js",
        swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css",
    )
    # Inject Vercel Analytics script
    html_content = html.body.decode("utf-8")
    analytics_script = '<script defer src="/_vercel/insights/script.js"></script>'
    html_content = html_content.replace('</head>', f'{analytics_script}</head>')
    return HTMLResponse(content=html_content)

@app.get("/redoc", response_class=HTMLResponse, include_in_schema=False)
async def redoc_html():
    html = get_redoc_html(
        openapi_url=app.openapi_url,
        title=app.title + " - ReDoc",
        redoc_js_url="https://cdn.jsdelivr.net/npm/redoc@next/bundles/redoc.standalone.js",
    )
    # Inject Vercel Analytics script
    html_content = html.body.decode("utf-8")
    analytics_script = '<script defer src="/_vercel/insights/script.js"></script>'
    html_content = html_content.replace('</head>', f'{analytics_script}</head>')
    return HTMLResponse(content=html_content)
