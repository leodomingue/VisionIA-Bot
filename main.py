from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

TOKEN_VERIFICACION = os.getenv("TOKEN_VERIFICACION")

@app.get("/webhook") #Permite escuchar petiicones tipo get para META
#Query para meta
async def verificar_webhook(
    hub_mode: str = Query(None, alias="hub.mode"), #Entrega subscribe
    hub_challenge: str = Query(None, alias="hub.challenge"), #Numero random para devolver
    hub_verify_token: str = Query(None, alias="hub.verify_token") #Token secreto del bot
):
    if hub_mode == "subscribe" and hub_verify_token == TOKEN_VERIFICACION: #Si es valida la peticion
        print("Webhook verificado por Meta (mi handshake)")
        return PlainTextResponse(content=hub_challenge, status_code=200)
    
    return PlainTextResponse("Error de autenticación", status_code=403)