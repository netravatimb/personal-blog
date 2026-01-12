


from fastapi import FastAPI
from app.routes import donor

app = FastAPI(title="Organ Donor Matcher ")

app.include_router(donor.router)

@app.get("/")
def home():
    return {"message": "Backend running successfully"}
