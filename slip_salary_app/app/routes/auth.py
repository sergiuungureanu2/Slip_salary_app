from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import timedelta
from app.utils.auth import (verify_password,
                            create_access_token,
                            get_db,
                            ACCESS_TOKEN_EXPIRE_MINUTES,
                            )
from app.models.manager import Manager

router = APIRouter(prefix="/auth", tags=["Auth"])

class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/login")
def login(request: LoginRequest, db: Session = Depends(get_db)):
    manager = db.query(Manager).filter(Manager.email == request.email).first()
    if not manager or not verify_password(request.password, manager.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": manager.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}
