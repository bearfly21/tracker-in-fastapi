from pydantic import BaseModel, field_validator, model_validator
from datetime import datetime


class UserCreateSchema(BaseModel):

    username:str
    password:str
    password2:str


    @field_validator("*", mode="before")
    def not_empty_validate(value):
        if not value:
            raise ValueError("Please fill all fields")
        return value
    

    @model_validator(mode="before")
    def validate_password(self):
        if self["password"] != self["password2"]:
            raise ValueError("passwords do not match")
        return self
    
    
class UserSchemas(BaseModel):

    id:int
    username:str
    created_at:datetime

class UserLoginSchema(BaseModel):

    username:str
    password:str
