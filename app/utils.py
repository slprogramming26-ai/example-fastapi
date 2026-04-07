from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated= "auto")

def hash(passwort: str):
    return pwd_context.hash(passwort)

def verify(plain_passwort, hashed_passwort):
    return pwd_context.verify(plain_passwort, hashed_passwort)