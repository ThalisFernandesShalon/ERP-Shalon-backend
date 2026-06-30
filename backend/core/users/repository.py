# libs imports

import bcrypt
import os



#utils imports 
from core.db import SessionLocal

#models imports 
from core.models.users import Users
from core.models.contas import Conta







def create_user(username: str, tipo_user: int, conta_id: str) -> dict:
    """
    Function used to create a new User in the database.
    @param username: str
    @param tipo_user: int
    @param conta_id: str (foreign key to contas table)
    @return dict with user data
    """
    database = SessionLocal()
    try:
        user = Users(
            nome_usuario=username,
            tipo_id=tipo_user,
            conta_id=conta_id,
        )
        database.add(user)
        database.commit()
        database.refresh(user)
        return {"user_id": str(user.user_id)}
    except Exception as e:
        database.rollback()
        print(f"Error creating user: {e}")
        return {"error": str(e)}
    finally:
        database.close()



def get_user_by_email(email: str) -> dict:
    """
    Function used to get a user by email, this function is used to validate user credentials during login.
    @param email: str
    @return dict with user data
    """
    database = SessionLocal()
    try:
        conta = database.query(Conta).filter(Conta.email_recup == email).first()
        if conta:
            return {"conta_id": str(conta.conta_id), "password": conta.password}
        else:
            return {"error": "User not found."}
    except Exception as e:
        print(f"Error fetching user by email: {e}")
        return {"error": str(e)}
    finally:
        database.close()
    

def get_user_by_login(email: str) -> dict:
    """
    Function used to get a user by login, this function is used to validate user credentials during login.
    @param login: str
    @return dict with user data
    """
    database = SessionLocal()
    try:
        conta = database.query(Conta).filter(Conta.email == email).first()
        if conta:
            role = ""
            user = database.query(Users).filter(Users.conta_id == conta.conta_id).first()
            if user:
                if user.tipo_id == 1:
                    role = 'admin'
                elif user.tipo_id == 2:
                    role = "gerencia"
                elif user.tipo_id == 3:
                    role = "usuario"
                else:
                    role = "guest"


                return {"conta_id": str(conta.conta_id), "password": conta.password, "role": role}
            else:
                return {"error": "User not found."}
        else:
            return {"error": "Account not found."}
    except Exception as e:
        print(f"Error fetching user by login: {e}")
        return {"error": str(e)}
    finally:
        database.close()


def create_conta(login: str, email: str, password: str, role: int, recovery_email: str) -> dict:
    """
    Function used to create a new Account in the database.
    @param login: str
    @param recovery_email: str
    @param email: str
    @param password: str
    @param role: int
    @return dict with account data
    """
    database = SessionLocal()

    salt = os.getenv("DATABASE_SALT")
    if not salt:
        return {"error": "Database salt not configured."}

    if password is None or password.strip() == "":
        return {"error": "Password cannot be empty."}
    else:

        passw = password.strip()
        hashed_password = bcrypt.hashpw(passw.encode('utf-8'), salt.encode('utf-8'))

        hashed_password_str = hashed_password.decode('utf-8')

        print(hashed_password_str)

        try:

            conta = Conta(
                login=login,
                email_recup=recovery_email,
                email=email,
                password=hashed_password_str
            )

            database.add(conta)
            database.commit()
            database.refresh(conta)

            user_result = create_user(
                username=login,
                tipo_user=role,
                conta_id=str(conta.conta_id)
            )
            if "error" in user_result:
                return user_result

            return {
                "message": "success",
                "conta_id": str(conta.conta_id),
                "user": user_result,
            }
        except Exception as e:
            database.rollback()
            print(f"Error creating account: {e}")
            return {"error": str(e)}
        finally:
            database.close()
