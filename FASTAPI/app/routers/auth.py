from fastapi import APIRouter, Depends, status, HTTPException, Response
from sqlalchemy.orm import Session
from .. import database, schemas, models, utils

router = APIRouter(tags = ['Authentication'])

@router.post('/login')
def login(user_credentials: schemas.Userlogin ,db: Session = Depends(database.get_db)):

    user = db.query(models.Users).filter(models.User.email == user_credentials.email).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Invalid Crededntials")

    if not utils.verify(user_credentials.password, user.password):
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail=f"Invalid Credentials")

    # Create a Tolen
    # return a Tolen 
    return {"Token" : "Example Token"}