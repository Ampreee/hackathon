
import json
import os
from fastapi import Request
from datetime import datetime, timezone
from openai import AsyncOpenAI
from dotenv import load_dotenv
from fastapi.responses import StreamingResponse
from fastapi import FastAPI
from tools import agent, Deps
load_dotenv()

app=FastAPI()

@app.post("/get-answer/")
async def get_answer(
    request: Request,
) -> StreamingResponse:
    print(request)
    body = await request.json()
    print(body)
    async def stream_response():
        now = datetime.now(timezone.utc)
        yield json.dumps({
            "role": "user",
            "timestamp": now.isoformat(),
        }).encode("utf-8") + b"\n"
        body = await request.json()
        user_prompt = body.get("url")
        print(body)
        print(user_prompt)
        openai = AsyncOpenAI()
        deps = Deps(openai=openai)
        answer = await agent.run(user_prompt, deps=deps)
        print("answer:", answer.output)
        yield json.dumps({
        "role": "model",
        "timestamp": now.isoformat(),
        "content": answer.output,
        }).encode("utf-8") + b"\n"

    return StreamingResponse(stream_response(), media_type="text/plain")