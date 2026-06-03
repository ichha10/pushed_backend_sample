from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from typing import Dict
from domain.security import verify_password, get_password_hash, create_access_token

router = APIRouter()

# Mock user database for initial implementation
# In a real app, you would fetch these from a database
# Passwords here are stored as bcrypt hashes of "12345"
MOCK_USERS_DB: Dict[str, dict] = {
    "Jitendra.kumar6@gmrgroup.in": {
        "username": "Jitendra.kumar6@gmrgroup.in",
        "hashed_password": get_password_hash("12345"),
        "is_active": True,
    },
    "admin": {
        "username": "admin",
        "hashed_password": get_password_hash("12345"),
        "is_active": True,
    }
}

class Token(BaseModel):
    access_token: str
    token_type: str

@router.post("/login", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    """Authenticate user and return a JWT token."""
    user = MOCK_USERS_DB.get(form_data.username)
    
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    # Generate token
    access_token = create_access_token(data={"sub": user["username"]})
    
    return {"access_token": access_token, "token_type": "bearer"}
