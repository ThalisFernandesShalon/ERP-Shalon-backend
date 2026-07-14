from flask import Blueprint, jsonify, request
from modules.trello import service as trello_service
from core.logger import LoggerInfos
import requests
import json

import os


logger = LoggerInfos("trello_routes")

bp = Blueprint('trello', __name__)


@bp.get('/cards')
def get_cards():
    try:
        cards = trello_service.get_all_cards()
        return jsonify(cards), 200
    except Exception as e:
        logger.error(f"Error getting cards: {e}")
        return jsonify({"error": str(e)}), 500


@bp.post('/sync')
def sync_trello():

    data = request.data
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    if data is not None and len(data) > 0:
        data_str = data.decode('utf-8')

        rep_data = data_str.replace('\\n', ' ')

        json_data = json.loads(rep_data)
    
        card_data = trello_service.get_card_by_id(json_data.get('cardId'))

        
        try:
            
            success = trello_service.insert_data_base(card_data)
            if "message" in success:
                return jsonify({"message": "Sync completed successfully"}), 200
            else:
                return jsonify({"error": "Sync failed"}), 500
        except Exception as e:
            logger.error(f"Error syncing Trello: {e}")
            return jsonify({"error": str(e)}), 500
