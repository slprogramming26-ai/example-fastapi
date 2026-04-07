
from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Optional
from pydantic.types import conint

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True
    


class PostCreate(PostBase):
    pass 

class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: UserOut
    model_config = ConfigDict(from_attributes=True)

class PostOut(BaseModel):
    post: Post   # ← kleines p
    votes: int

    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    email: EmailStr
    passwort: str
    


class UserLogin(BaseModel):
    email: EmailStr
    passwort: str


class Token(BaseModel):
    access_token : str
    toke_type : str
    

class TokenData(BaseModel):
    id: int


class Vote(BaseModel):
    post_id: int
    dir: int = Field(le=1)