# Integração com o Trello

## Visão Geral

Esta integração permite sincronizar automaticamente os cartões de um board do Trello com a base de dados e uma planilha Excel.

## Funcionalidades

- Sincronização automática a cada 60 minutos
- Sincronização manual via API
- Atualização da planilha Excel com os dados dos cartões
- Logs detalhados de todas as operações

## Configuração

### 1. Obter credenciais do Trello

1. Acesse https://trello.com/app-key
2. Copie sua "API Key"
3. Clique em "Token" para gerar um token de acesso
4. Autorize o aplicativo e copie o token gerado

### 2. Configurar o arquivo .env

Adicione as seguintes variáveis ao arquivo `.env`:

```env
# Trello Integration
TRELLO_API_KEY="sua-api-key-aqui"
TRELLO_TOKEN="seu-token-aqui"
TRELLO_BOARD_ID="id-do-seu-board"

# Excel File Path
EXCEL_FILE_PATH="trello_cards.xlsx"
```

### 3. Obter o ID do Board

1. Acesse o board no Trello
2. Copie o ID da URL (é a parte entre `b/` e o nome do board)
   - Exemplo: `https://trello.com/b/ABC123/nome-do-board` → ID é `ABC123`

## Uso

### Criar tabelas no banco de dados

```bash
source ven/bin/activate
python create_tables.py
```

### Executar o servidor Flask

```bash
source ven/bin/activate
python app.py
```

### Executar o agendador

```bash
source ven/bin/activate
python scheduler.py
```

### Executar teste da integração

```bash
source ven/bin/activate
python test_trello_sync.py
```

## API Endpoints

### Listar todos os cartões sincronizados

```
GET /api/v1/trello/cards
```

### Executar sincronização manual

```
POST /api/v1/trello/sync
```

## Estrutura de Dados

### TrelloBoard

| Campo | Tipo | Descrição |
|-------|------|-----------|
| board_id | UUID | ID interno do board |
| trello_board_id | String | ID do board no Trello |
| name | String | Nome do board |
| url | String | URL do board |
| ativo | Boolean | Status do board |
| created_at | DateTime | Data de criação |
| updated_at | DateTime | Data da última atualização |

### TrelloList

| Campo | Tipo | Descrição |
|-------|------|-----------|
| list_id | UUID | ID interno da lista |
| trello_list_id | String | ID da lista no Trello |
| name | String | Nome da lista |
| board_id | UUID | ID do board pai |
| pos | String | Posição da lista |
| ativo | Boolean | Status da lista |
| created_at | DateTime | Data de criação |
| updated_at | DateTime | Data da última atualização |

### TrelloCard

| Campo | Tipo | Descrição |
|-------|------|-----------|
| card_id | UUID | ID interno do cartão |
| trello_card_id | String | ID do cartão no Trello |
| name | String | Nome do cartão |
| description | Text | Descrição do cartão |
| list_id | UUID | ID da lista pai |
| trello_list_id | String | ID da lista no Trello |
| url | String | URL do cartão |
| short_url | String | URL curta do cartão |
| pos | String | Posição do cartão |
| due_date | DateTime | Data de vencimento |
| date_last_activity | DateTime | Data da última atividade |
| ativo | Boolean | Status do cartão |
| created_at | DateTime | Data de criação |
| updated_at | DateTime | Data da última atualização |

## Logs

Os logs são salvos na pasta `logs/` com rotação automática. Níveis de log disponíveis:

- DEBUG: Informações detalhadas de debug
- INFO: Informações gerais de execução
- WARNING: Avisos importantes
- ERROR: Erros durante a execução
- CRITICAL: Erros críticos que impedem a execução
