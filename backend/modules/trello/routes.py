from flask import Blueprint, jsonify
from modules.trello import service as trello_service
from core.logger import LoggerInfos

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
    try:
        success = trello_service.sync_trello_data()
        if success:
            return jsonify({"message": "Sync completed successfully"}), 200
        else:
            return jsonify({"error": "Sync failed"}), 500
    except Exception as e:
        logger.error(f"Error syncing Trello: {e}")
        return jsonify({"error": str(e)}), 500
