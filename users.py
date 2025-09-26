from warnings import deprecated
from passlib.context import CryptContext

pwd_context=CryptContext(schemes= ["bcrypt"], deprecated="auto")

fake_users_db={
    "ali":{
        "username":"ali",
        "hashed_password":pwd_context.hash("123"),
        "id":1
    }
}
def verify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

def authenticate_user(username:str,password:str):
    user=fake_users_db.get(username)
    if not user :
        return False
    if not verify_password(password,user["hashed_password"]):
        return False
    return user
