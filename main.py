from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from schemas import UserLogin, TokenResponse
from users import authenticate_user
from auth import create_access_token, verify_token

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
@app.get("/")
def root():
    return {"message": "Hello, FastAPI is running!"}
# Login route
@app.post("/login", response_model=TokenResponse)
def login(user: UserLogin):
    db_user = authenticate_user(user.username, user.password)
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"user_id": db_user["id"], "username": db_user["username"]})
    return {"access_token": token, "token_type": "bearer"}

# Protected route
@app.get("/protected")
def protected_route(token: str = Depends(oauth2_scheme)):
    payload = verify_token(token)
    return {"message": f"Hello {payload['username']}, you are authorized!"}
