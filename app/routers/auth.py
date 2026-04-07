from fastapi import APIRouter, Depends, status, HTTPException, Response
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from .. import database, schemas, models, utils, oauth2


router = APIRouter(tags=["Authentication"])

@router.post('/login')
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_dp)):

    user = db.query(models.User).filter(models.User.email == user_credentials.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"invalid credentials")
    
    if not utils.verify(user_credentials.password, user.passwort):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"invalid credentials")
    
    access_token = oauth2.create_acces_token(data={"user_id": user.id})
    
    return {"acces_token": access_token,
             " token_type" : "bearer"
            }