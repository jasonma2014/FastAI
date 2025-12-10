from fastapi import FastAPI

def get_db():
    db = ...
    try:
        yield db
    finally:
        db.close()
        
app = FastAPI()

@app.get(f"users/{email}/messages")
def get_current_user_messages(email: str, db = Depends(get_db)):
    user = db.query(...)
    messages = db.query(...)
    return messages

