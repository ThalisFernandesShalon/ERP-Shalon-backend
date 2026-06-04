from core.users import repository as user_repository
import bcrypt
import os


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


def generate_token(user_id: str) -> str:
    """
    Function used to generate a token for a user, this function is used to generate a token during login.
    @param user_id: str
    @return str token
    """
    # Implement token generation logic here (e.g., using JWT)
    pass



def login_user(login: str, password:str) -> dict:
    """
    Function used to login a user, and generate a token, for authw
    """

    salt = os.getenv("DATABSE_SALT")
    if not salt:
        return {"error": "Database salt not configured."}
    
    if login and password:
        get_user = user_repository.get_user_by_login(login)

        if "error" in get_user:
            return get_user

        validate_password = bcrypt.checkpw(password.encode('utf-8'), get_user["password"].encode('utf-8'))

        if validate_password:

            token = generate_token(get_user["conta_id"])
            return {"message": "Login successful.", "token": token}
        
        else:
            return {"error": "Invalid credentials."}
    else:
        return {"error": "Missing required fields."}