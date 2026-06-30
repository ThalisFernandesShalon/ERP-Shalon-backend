from core.users import repository as user_repository
import bcrypt
import os
from datetime import datetime, timedelta, UTC

from core.db import SessionLocal

from core.auth import generate_token, decode_token

import jwt


def create_user(username: str, email_recup: str, password: str, role: int) -> dict:
    """
    Function used to register a new user and associated account.
    @param username: str
    @param email_recup: str
    @param password: str
    @param role: int
    @return dict with created account and user data
    """
    return user_repository.create_conta(username, email_recup, password, role)



def     login_user(email: str, password:str) -> dict:
    """
    Function used to login a user, and generate a token, for authw
    """

    salt = os.getenv("DATABASE_SALT")
    if not salt:
        return {"error": "Database salt not configured."}
    
    if email and password:
        get_user = user_repository.get_user_by_login(email)

        if "error" in get_user:
            return {"error": "User not found."}

        validate_password = bcrypt.checkpw(password.encode('utf-8'), get_user["password"].encode('utf-8'))

        if validate_password:

            token = generate_token(get_user["conta_id"], get_user["role"])
            return {"message": "Login successful.", "token": token}
        
        else:
            return {"error": "Invalid credentials."}
    else:
        return {"error": "Missing required fields."}