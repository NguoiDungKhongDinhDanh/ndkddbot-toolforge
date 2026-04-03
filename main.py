from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get('/', response_class=HTMLResponse)
async def hello() -> str:
	return '<h1>NDKDDBot</h1>'
