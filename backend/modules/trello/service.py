import requests
from datetime import datetime
from openpyxl import Workbook, load_workbook
import os
from core.config import Config
from core.logger import LoggerInfos
from modules.trello import repository as trello_repo



logger = LoggerInfos("trello_service")

TRELLO_API_BASE = "https://api.trello.com/1"


def get_trello_board():
    api_key = Config.TRELLO_API_KEY
    token = Config.TRELLO_TOKEN
    board_id = Config.TRELLO_BOARD_ID

    if api_key and token and board_id:
        try:
            url = f"{TRELLO_API_BASE}/boards/{board_id}"
            params = {
                "key": api_key,
                "token": token
            }
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error getting Trello board: {e}")
            return None
    else:
        logger.warning("Trello API key, token or board ID not configured")
        return None


def get_trello_lists(board_id):
    api_key = Config.TRELLO_API_KEY
    token = Config.TRELLO_TOKEN
    try:
        url = f"{TRELLO_API_BASE}/boards/{board_id}/lists"
        params = {
            "key": api_key,
            "token": token
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        logger.error(f"Error getting Trello lists: {e}")
        return []


def get_trello_cards(board_id):
    api_key = Config.TRELLO_API_KEY
    token = Config.TRELLO_TOKEN
    try:
        url = f"{TRELLO_API_BASE}/boards/{board_id}/cards"
        params = {
            "key": api_key,
            "token": token
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        logger.error(f"Error getting Trello cards: {e}")
        return []


def parse_date(date_str):
    if date_str:
        try:
            return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        except Exception as e:
            logger.error(f"Error parsing date {date_str}: {e}")
            return None
    return None


def sync_trello_data():
    logger.info("Starting Trello sync...")

    trello_board = get_trello_board()
    if not trello_board:
        logger.error("Could not get Trello board")
        return False

    # Sync board
    board = trello_repo.get_board_by_trello_id(trello_board["id"])
    if board:
        board = trello_repo.update_board(board, name=trello_board["name"], url=trello_board["url"])
    else:
        board = trello_repo.create_board(
            trello_board_id=trello_board["id"],
            name=trello_board["name"],
            url=trello_board["url"]
        )

    if not board:
        logger.error("Could not create/update board")
        return False

    # Sync lists
    trello_lists = get_trello_lists(trello_board["id"])
    list_map = {}

    for trello_list in trello_lists:
        db_list = trello_repo.get_list_by_trello_id(trello_list["id"])
        if db_list:
            db_list = trello_repo.update_list(db_list, name=trello_list["name"], pos=str(trello_list["pos"]))
        else:
            db_list = trello_repo.create_list(
                trello_list_id=trello_list["id"],
                name=trello_list["name"],
                board_id=board.board_id,
                pos=str(trello_list["pos"])
            )
        list_map[trello_list["id"]] = db_list

    # Sync cards
    trello_cards = get_trello_cards(trello_board["id"])

    for trello_card in trello_cards:
        db_card = trello_repo.get_card_by_trello_id(trello_card["id"])
        list_obj = list_map.get(trello_card["idList"])

        if not list_obj:
            continue

        due_date = parse_date(trello_card.get("due"))
        date_last_activity = parse_date(trello_card.get("dateLastActivity"))

        if db_card:
            db_card = trello_repo.update_card(
                card=db_card,
                name=trello_card["name"],
                description=trello_card.get("desc"),
                list_id=list_obj.list_id,
                trello_list_id=trello_card["idList"],
                url=trello_card["url"],
                short_url=trello_card["shortUrl"],
                pos=str(trello_card["pos"]),
                due_date=due_date,
                date_last_activity=date_last_activity
            )
        else:
            db_card = trello_repo.create_card(
                trello_card_id=trello_card["id"],
                name=trello_card["name"],
                description=trello_card.get("desc"),
                list_id=list_obj.list_id,
                trello_list_id=trello_card["idList"],
                url=trello_card["url"],
                short_url=trello_card["shortUrl"],
                pos=str(trello_card["pos"]),
                due_date=due_date,
                date_last_activity=date_last_activity
            )

    logger.info("Trello sync completed")

    # Update Excel
    update_excel_file()

    return True


def update_excel_file():
    logger.info("Updating Excel file...")
    file_path = Config.EXCEL_FILE_PATH
    cards = trello_repo.get_all_cards()

    try:
        if os.path.exists(file_path):
            wb = load_workbook(file_path)
            ws = wb.active
        else:
            wb = Workbook()
            ws = wb.active
            # Headers
            ws.append([
                "Card ID",
                "Trello Card ID",
                "Name",
                "Description",
                "List",
                "URL",
                "Short URL",
                "Due Date",
                "Last Activity",
                "Created At",
                "Updated At"
            ])

        # Clear existing data (except headers)
        while ws.max_row > 1:
            ws.delete_rows(2, ws.max_row - 1)

        # Add new data
        for card in cards:
            ws.append([
            card["card_id"],
            card["trello_card_id"],
            card["name"],
            card["description"],
            card["list_name"],
            card["url"],
            card["short_url"],
            card["due_date"],
            card["date_last_activity"],
            card["created_at"],
            card["updated_at"]
        ])

        wb.save(file_path)
        logger.info(f"Excel file updated: {file_path}")
        return True
    except Exception as e:
        logger.error(f"Error updating Excel file: {e}")
        return False


def get_all_cards():
    return trello_repo.get_all_cards()


def get_card_by_id(card_id: str) -> dict:
    return trello_repo.get_card_by_id(card_id)


def insert_data_base(dashboard_data: dict) -> dict:
    try:
        trello_repo.save_dashboard_data(dashboard_data)
        return {"message": "Data inserted successfully"}
    except Exception as e:
        logger.error(f"Error inserting data into database: {e}")
        return {"error": str(e)}