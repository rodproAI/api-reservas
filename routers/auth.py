from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
# Importamos las herramientas que acabamos de crear en security.py
from security import verify_password, create_access_token, users_db

router = APIRouter(tags=["Autenticacion"])

class Token(BaseModel): # [cite: 34]
    access_token: str
    token_type: str

# Endpoint para generar el token [cite: 72]
@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    user = users_db.get(form_data.username) # [cite: 76]
    
    if not user or not verify_password(form_data.password, user["hashed_password"]): # [cite: 77, 78]
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    access_token = create_access_token(data={"sub": user["username"]}) # [cite: 83]
    return {"access_token": access_token, "token_type": "bearer"} # [cite: 85]