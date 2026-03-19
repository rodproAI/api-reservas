from datetime import datetime, timedelta
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext

# --- CONFIGURACIÓN DE SEGURIDAD ---
SECRET_KEY = "tu_llave_secreta_para_desarrollo_no_compartir" # [cite: 22]
ALGORITHM = "HS256" # [cite: 22]
ACCESS_TOKEN_EXPIRE_MINUTES = 30 # [cite: 23]

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") # [cite: 25]
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token") # [cite: 27]

# Base de datos ficticia del PDF (Contraseña real: "secret") [cite: 37, 41]
users_db = {
    "juanito": {
        "username": "juanito",
        "email": "juan@example.com",
        "hashed_password": pwd_context.hash("secret"),
    }
}

def verify_password(plain_password, hashed_password): # [cite: 45]
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict): # [cite: 47]
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(token: str = Depends(oauth2_scheme)): # [cite: 54]
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token invalido o expirado",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = users_db.get(username)
    if user is None:
        raise credentials_exception
    return user