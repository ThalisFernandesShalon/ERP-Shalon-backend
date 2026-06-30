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
    elif not all(key in data for key in ("name", "password", "recoveryEmail")):
        return jsonify({"error": "Missing required fields"}), 400
    else:
        login = data["name"]
        email = data["email"]
        recovery_email = data["recoveryEmail"]
        password = data["password"]
        role = 1 # Default role

        if role not in range(0,5):
            return jsonify({"error": "Invalid role"}), 400

        try:
            result = user_repository.create_conta(login, email, password, role, recovery_email)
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

        if "error" in result:
            return jsonify(result), 400
        else:
            return jsonify({"token": result["token"]}), 200 



@bp.post('/logout')
def logout_user():
    ##
    # Function used to logout a user, this function 
    # should receive the token in the header and invalidate it
    #
    ##


    return {}


