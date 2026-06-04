from flask import Blueprint, request, jsonify
from core.users import service as user_service
from core.users import repository as user_repository



bp = Blueprint('users', __name__)


@bp.post('/register')
def register_user() -> dict:    
    ##
    # Function used to register a 
    # new user in the database, this function 
    # should receive a json with user data
    #
    #    email: str
    #    password: str
    #    role: str (admin, gestor, vendedor)
    #    
    ##

    data = request.get_json()

    if not data:
        return jsonify({"error": "No data provided"}), 400
    elif not all(key in data for key in ("login", "password", "email_recup", "role")):
        return jsonify({"error": "Missing required fields"}), 400
    else:
        login = data["login"]
        email = data["email_recup"]
        password = data["password"]
        role = data["role"]

        if role not in range(0,5):
            return jsonify({"error": "Invalid role"}), 400

        try:
            result = user_repository.create_conta(login, email, password, role)
            if "error" in result:
                return jsonify(result), 400
            return jsonify({"message": "User and account created successfully"}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 500


@bp.post('/login')
def login_user():
    ##
    # Function used to login a user, this function 
    # should receive a json with user data
    #
    #    email: str
    #    password: str
    #    
    ##

    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    elif not all(key in data for key in ("email", "password")):
        return jsonify({"error": "Missing required fields"}), 400
    else:
        email = data["email"]
        password = data["password"]

       ##
       #
       # Call the service to validate Users credentials and generate a token
       # 
       ##

        result = user_service.login_user(email, password)



    return {}


@bp.post('/logout')
def logout_user():
    ##
    # Function used to logout a user, this function 
    # should receive the token in the header and invalidate it
    #
    ##


    return {}


