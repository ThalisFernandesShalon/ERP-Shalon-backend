from core.models.trello import TrelloBoard, TrelloList, TrelloCard
from core.db import SessionLocal
from core.logger import LoggerInfos
from datetime import datetime

logger = LoggerInfos("trello_repository")


def get_board_by_trello_id(trello_board_id: str):
    database = SessionLocal()
    try:
        return database.query(TrelloBoard).filter(TrelloBoard.trello_board_id == trello_board_id).first()
    except Exception as e:
        logger.error(f"Error getting board by Trello ID: {e}")
        return None
    finally:
        database.close()


def create_board(trello_board_id: str, name: str, url: str = None):
    database = SessionLocal()
    try:
        board = TrelloBoard(
            trello_board_id=trello_board_id,
            name=name,
            url=url
        )
        database.add(board)
        database.commit()
        database.refresh(board)
        return board
    except Exception as e:
        logger.error(f"Error creating board: {e}")
        database.rollback()
        return None
    finally:
        database.close()


def update_board(board: TrelloBoard, name: str = None, url: str = None):
    database = SessionLocal()
    try:
        db_board = database.query(TrelloBoard).filter(TrelloBoard.board_id == board.board_id).first()
        if db_board:
            if name:
                db_board.name = name
            if url:
                db_board.url = url
            database.commit()
            database.refresh(db_board)
            return db_board
        return None
    except Exception as e:
        logger.error(f"Error updating board: {e}")
        database.rollback()
        return None
    finally:
        database.close()


def get_list_by_trello_id(trello_list_id: str):
    database = SessionLocal()
    try:
        return database.query(TrelloList).filter(TrelloList.trello_list_id == trello_list_id).first()
    except Exception as e:
        logger.error(f"Error getting list by Trello ID: {e}")
        return None
    finally:
        database.close()


def create_list(trello_list_id: str, name: str, board_id: str, pos=None):
    database = SessionLocal()
    try:
        trello_list = TrelloList(
            trello_list_id=trello_list_id,
            name=name,
            board_id=board_id,
            pos=pos
        )
        database.add(trello_list)
        database.commit()
        database.refresh(trello_list)
        return trello_list
    except Exception as e:
        logger.error(f"Error creating list: {e}")
        database.rollback()
        return None
    finally:
        database.close()


def update_list(trello_list, name=None, pos=None):
    database = SessionLocal()
    try:
        db_list = database.query(TrelloList).filter(TrelloList.list_id == trello_list.list_id).first()
        if db_list:
            if name:
                db_list.name = name
            if pos:
                db_list.pos = pos
            database.commit()
            database.refresh(db_list)
            return db_list
        return None
    except Exception as e:
        logger.error(f"Error updating list: {e}")
        database.rollback()
        return None
    finally:
        database.close()


def get_card_by_trello_id(trello_card_id: str):
    database = SessionLocal()
    try:
        return database.query(TrelloCard).filter(TrelloCard.trello_card_id == trello_card_id).first()
    except Exception as e:
        logger.error(f"Error getting card by Trello ID: {e}")
        return None
    finally:
        database.close()


def create_card(trello_card_id: str, name: str, description, list_id, trello_list_id,
                url=None, short_url=None, pos=None, due_date=None, date_last_activity=None):
    database = SessionLocal()
    try:
        card = TrelloCard(
            trello_card_id=trello_card_id,
            name=name,
            description=description,
            list_id=list_id,
            trello_list_id=trello_list_id,
            url=url,
            short_url=short_url,
            pos=pos,
            due_date=due_date,
            date_last_activity=date_last_activity
        )
        database.add(card)
        database.commit()
        database.refresh(card)
        return card
    except Exception as e:
        logger.error(f"Error creating card: {e}")
        database.rollback()
        return None
    finally:
        database.close()


def update_card(card, name=None, description=None, list_id=None, trello_list_id=None,
                url=None, short_url=None, pos=None, due_date=None, date_last_activity=None):
    database = SessionLocal()
    try:
        db_card = database.query(TrelloCard).filter(TrelloCard.card_id == card.card_id).first()
        if db_card:
            if name is not None:
                db_card.name = name
            if description is not None:
                db_card.description = description
            if list_id is not None:
                db_card.list_id = list_id
            if trello_list_id is not None:
                db_card.trello_list_id = trello_list_id
            if url is not None:
                db_card.url = url
            if short_url is not None:
                db_card.short_url = short_url
            if pos is not None:
                db_card.pos = pos
            if due_date is not None:
                db_card.due_date = due_date
            if date_last_activity is not None:
                db_card.date_last_activity = date_last_activity
            database.commit()
            database.refresh(db_card)
            return db_card
        return None
    except Exception as e:
        logger.error(f"Error updating card: {e}")
        database.rollback()
        return None
    finally:
        database.close()


def get_all_cards():
    database = SessionLocal()
    try:
        cards = database.query(TrelloCard).all()
        result = []
        for card in cards:
            result.append({
                "card_id": str(card.card_id),
                "trello_card_id": card.trello_card_id,
                "name": card.name,
                "description": card.description,
                "list_id": str(card.list_id),
                "trello_list_id": card.trello_list_id,
                "list_name": card.list.name if card.list else None,
                "url": card.url,
                "short_url": card.short_url,
                "due_date": card.due_date.isoformat() if card.due_date else None,
                "date_last_activity": card.date_last_activity.isoformat() if card.date_last_activity else None,
                "created_at": card.created_at.isoformat(),
                "updated_at": card.updated_at.isoformat()
            })
        return result
    except Exception as e:
        logger.error(f"Error getting all cards: {e}")
        return []
    finally:
        database.close()
