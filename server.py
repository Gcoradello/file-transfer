import shutil
import socket
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def index():
    return (BASE_DIR / "templates" / "index.html").read_text()


@app.post("/upload")
async def upload(files: list[UploadFile] = File(...)):
    saved = []
    for file in files:
        dest = UPLOAD_DIR / file.filename
        if dest.exists():
            stem = Path(file.filename).stem
            suffix = Path(file.filename).suffix
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            dest = UPLOAD_DIR / f"{stem}_{timestamp}{suffix}"
        with dest.open("wb") as f:
            shutil.copyfileobj(file.file, f)
        saved.append(dest.name)
    return JSONResponse({"saved": saved})


if __name__ == "__main__":
    hostname = socket.gethostname()
    try:
        local_ip = socket.gethostbyname(hostname)
    except Exception:
        local_ip = "127.0.0.1"
    print(f"\n  Servidor rodando!")
    print(f"  Acesse nesta maquina:  http://localhost:8000")
    print(f"  Acesse pela rede:      http://{local_ip}:8000\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
