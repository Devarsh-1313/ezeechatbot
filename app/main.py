from fastapi import FastAPI
from app.routes import upload, chat, stats

app = FastAPI(title="EzeeChatBot API")

app.include_router(upload.router)
app.include_router(chat.router)
app.include_router(stats.router)

@app.get("/")
def root():
    return {"message": "EzeeChatBot Running 🚀"}