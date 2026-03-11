from fastapi import FastAPI, WebSocket
import asyncio

from llm import stream_llm
from chunker import chunk_stream
from tts import speak

app = FastAPI()


@app.websocket("/ws")

async def ws_endpoint(ws: WebSocket):

    await ws.accept()

    prompt = await ws.receive_text()
    print("PROMPT:", prompt)

    loop = asyncio.get_event_loop()

    token_stream = stream_llm(prompt)

    for kind, data in chunk_stream(token_stream):

        if kind == "text":
            await ws.send_text(data)

        if kind == "speech":

            loop.run_in_executor(
                None,
                speak,
                data
            )