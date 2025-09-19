from passlib.hash import bcrypt

from database import SessionLocal
from .models import User

def hash_password(password):
    return bcrypt.hash(password)

def verify_password(password, hashed_password):
    return bcrypt.verify(password, hashed_password)

def check_user(user_data):
    db = SessionLocal()
    user = db.query(User).filter(User.username == user_data.username).first()
    db.close()
    if user:
        is_password_correct = verify_password(user_data.password, user.password)
        if is_password_correct:
            return user
        return 

