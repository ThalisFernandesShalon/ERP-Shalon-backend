from flask import Blueprint, request, jsonify
from modules.trello import service as trello_service



"""
    Routes with trello connection:
"""


bp = Blueprint('trello', __name__)



@bp.post('/board')
def create_board_request() -> dict:
    """
        Function to create a board in trello
    """

    return {}   