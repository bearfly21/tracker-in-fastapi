from http.client import HTTPException
from fastapi import APIRouter, Depends, status
from .auth_handler import generate_token
from .models import User
from database import get_db
from .schemas import UserCreateSchema, UserLoginSchema, UserSchemas
from .utils import check_user, hash_password, verify_password

auth_route = APIRouter()



@auth_route.post("/register", response_model=UserSchemas, status_code=status.HTTP_201_CREATED)
async def user_register(user_data: UserCreateSchema, db = Depends(get_db)):
    is_user_exists = check_user(user_data)
    if is_user_exists:
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
    password_hash = hash_password(user_data.password)
    user = User(username = user_data.username, password = password_hash)
    db.add(user)
    db.commit()
    db.refresh(user) 
    return user


@auth_route.post("/login", status_code=status.HTTP_200_OK)
async def user_login(user_data: UserLoginSchema, db = Depends(get_db)):
    user = check_user(user_data)
    if not user or not verify_password(user_data.password, user.password):
        return HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return generate_token(user.id)


