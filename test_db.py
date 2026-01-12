from app.database import engine

try:
    with engine.connect() as conn:
        print("Oracle database connected successfully")
except Exception as e:
    print("Connection error:", e)
