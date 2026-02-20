# dependencies.py
from fastapi import Depends, HTTPException
from models import User
from routers.auth import get_current_user

def is_admin(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user
