import jwt
import datetime

SECRET = "this_is_a_super_secure_secret_key_123456"

def generate_token():
    payload = {
        "user": "ripa",
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
    }
    return jwt.encode(payload, SECRET, algorithm="HS256")

def verify_token(token):
    try:
        jwt.decode(token, SECRET, algorithms=["HS256"])
        return True
    except:
        return False