import requests
import json

LLM_URL = "http://localhost:8000/v1/chat/completions"

def stream_llm(prompt):

    payload = {
        "model": "qwen2.5-7b-instruct",
        "messages":[{"role":"user","content":prompt}],
        "stream": True
    }

    r = requests.post(LLM_URL, json=payload, stream=True)

    for line in r.iter_lines():

        if not line:
            continue

        line = line.decode("utf-8")

        if line.startswith("data: "):
            data = line[6:]

            if data == "[DONE]":
                break

            token = json.loads(data)["choices"][0]["delta"].get("content")

            if token:
                yield token