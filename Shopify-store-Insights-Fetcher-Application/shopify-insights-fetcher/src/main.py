from fastapi import FastAPI
from api.routes import router as api_router
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import pathlib

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Shopify Insights Fetcher API"}

app.include_router(api_router)

# Mount static UI
static_dir = pathlib.Path(__file__).parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")


@app.get("/ui", response_class=HTMLResponse)
def ui():
    index = static_dir / "index.html"
    if index.exists():
        return index.read_text(encoding="utf-8")
    return HTMLResponse("<h3>UI not found</h3>")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)