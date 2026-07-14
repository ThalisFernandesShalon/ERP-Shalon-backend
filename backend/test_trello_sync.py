#!/usr/bin/env python3
"""
Script de teste para a integração com o Trello.
"""
from core.config import Config
from core.logger import configure_logging, LoggerInfos
from modules.trello import service as trello_service

configure_logging()
logger = LoggerInfos("test_trello")


def test_trello_config():
    """Testa se as configurações do Trello estão definidas."""
    logger.info("Testando configurações do Trello...")
    has_api_key = bool(Config.TRELLO_API_KEY)
    has_token = bool(Config.TRELLO_TOKEN)
    has_board_id = bool(Config.TRELLO_BOARD_ID)
    
    logger.info(f"TRELLO_API_KEY definida: {has_api_key}")
    logger.info(f"TRELLO_TOKEN definido: {has_token}")
    logger.info(f"TRELLO_BOARD_ID definido: {has_board_id}")
    
    return has_api_key and has_token and has_board_id


def test_get_board():
    """Testa a busca do board no Trello."""
    logger.info("Testando busca do board...")
    board = trello_service.get_trello_board()
    if board:
        logger.info(f"Board encontrado: {board.get('name')}")
        logger.info(f"Board ID: {board.get('id')}")
        logger.info(f"Board URL: {board.get('url')}")
        return True
    else:
        logger.error("Não foi possível encontrar o board")
        return False


def test_get_lists():
    """Testa a busca das listas do board."""
    logger.info("Testando busca das listas...")
    board_id = Config.TRELLO_BOARD_ID
    lists = trello_service.get_trello_lists(board_id)
    if lists:
        logger.info(f"Encontradas {len(lists)} listas:")
        for lst in lists:
            logger.info(f"  - {lst.get('name')} (ID: {lst.get('id')})")
        return True
    else:
        logger.warning("Nenhuma lista encontrada")
        return False


def test_get_cards():
    """Testa a busca dos cartões do board."""
    logger.info("Testando busca dos cartões...")
    board_id = Config.TRELLO_BOARD_ID
    cards = trello_service.get_trello_cards(board_id)
    if cards:
        logger.info(f"Encontrados {len(cards)} cartões")
        # Mostra os primeiros 5 cartões
        for card in cards[:5]:
            logger.info(f"  - {card.get('name')} (ID: {card.get('id')})")
        if len(cards) > 5:
            logger.info(f"  ... e mais {len(cards) - 5} cartões")
        return True
    else:
        logger.warning("Nenhum cartão encontrado")
        return False


def test_full_sync():
    """Testa a sincronização completa."""
    logger.info("Testando sincronização completa...")
    success = trello_service.sync_trello_data()
    if success:
        logger.info("Sincronização concluída com sucesso!")
        return True
    else:
        logger.error("Sincronização falhou")
        return False


def main():
    """Executa todos os testes."""
    logger.info("=" * 60)
    logger.info("INICIANDO TESTES DA INTEGRAÇÃO COM TRELLO")
    logger.info("=" * 60)
    
    results = []
    
    # Teste 1: Configurações
    results.append(("Configurações", test_trello_config()))
    
    # Testes 2-4: API do Trello (apenas se configurações estiverem ok)
    if results[0][1]:
        results.append(("Busca do Board", test_get_board()))
        results.append(("Busca das Listas", test_get_lists()))
        results.append(("Busca dos Cartões", test_get_cards()))
        results.append(("Sincronização Completa", test_full_sync()))
    
    # Relatório final
    logger.info("=" * 60)
    logger.info("RELATÓRIO FINAL")
    logger.info("=" * 60)
    for test_name, result in results:
        status = "✓ OK" if result else "✗ FALHA"
        logger.info(f"{test_name:<30} {status}")
    
    all_passed = all(r[1] for r in results)
    logger.info("=" * 60)
    if all_passed:
        logger.info("TODOS OS TESTES PASSARAM!")
    else:
        logger.error("ALGUNS TESTES FALHARAM")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
