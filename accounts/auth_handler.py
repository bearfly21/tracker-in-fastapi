import time 
import jwt
from decouple import config

JWT_SECRET = config("secret")
JWT_ALGORITHM = config("algorithm")

def token_response(token: str):
    return {
        "access_token": token
    }

def generate_token(user_id: str):
    payload = {
        "user_id": user_id,
        "exp": time.time() + 300  
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token_response(token)








# def decode_jwt(token):
#     try:
#         decoded_token = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
#         return decoded_token if decoded_token["exp"] >= time.time() else None
#     except:
#         return {}
    


# def decode_jwt(token: str):
#     try:
#         decoded_token = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
#         return decoded_token
#     except jwt.ExpiredSignatureError:
#         return None
#     except jwt.InvalidTokenError:
#         return None



def decode_jwt(token: str):
    try:
        print("Decoding token:", token)  # Log the raw token
        decoded_token = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        print("Decoded token:", decoded_token)
        if decoded_token.get("exp", 0) < time.time():
            print("Token expired")
            return None
        return decoded_token
    except jwt.ExpiredSignatureError:
        print("Token expired exception")
        return None
    except jwt.InvalidTokenError as e:
        print("Invalid token error:", e)
        return None
    except Exception as e:
        print("Unexpected error decoding token:", e)
        return None