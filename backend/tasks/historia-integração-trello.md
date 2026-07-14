# História: Sincronização Automática dos Cards do Trello para Base de Dados e Planilha

## História de Usuário

**Como** gestor do projeto,

**Quero** que os cartões do Trello sejam sincronizados automaticamente com a base de dados e uma planilha de acompanhamento,

**Para que** as informações estejam sempre atualizadas, permitindo a criação de indicadores, dashboards e análises sem necessidade de atualização manual.

---

# Objetivo

Implementar uma rotina automática de sincronização utilizando a API do Trello e cron jobs do linux, responsável por consultar periodicamente um board configurado, processar seus cartões e atualizar a base de dados e a planilha de acompanhamento.

---

# Regras de Negócio

## Configuração

- O identificador (`Board ID`) do Trello deverá ser configurável através de arquivo de configuração ou variável de ambiente.
- O processo deverá utilizar este identificador para localizar o board a ser sincronizado.

---

## Sincronização

A rotina deverá ser executada automaticamente a cada **60 minutos**.

Durante cada execução deverá:

1. Ler o `Board ID` configurado.
2. Consultar a API do Trello.
3. Obter todas as listas pertencentes ao board.
4. Obter todos os cartões do board.
5. Relacionar cada cartão à sua respectiva lista.
6. Extrair as informações necessárias para atualização da base.
7. Inserir novos registros quando necessário.
8. Atualizar registros existentes quando houver alterações.
9. Atualizar a planilha Excel com os dados sincronizados.

---

## Dados mínimos dos cartões

Cada cartão deverá possuir, no mínimo:

- ID do cartão;
- Nome;
- Descrição;
- Lista atual;
- Data de criação;
- Data da última atualização (quando disponível).

---

## Atualização

- Cartões existentes deverão ser atualizados.
- Novos cartões deverão ser inseridos.
- Cartões removidos poderão ser marcados como inativos ou removidos conforme regra futura.

---

# Critérios de Aceitação

## tarefa 1 — Execução automática

**Dado** que o agendador está ativo

**Quando** completar 60 minutos

**Então**
- a sincronização deverá ser iniciada automaticamente.

---

## tarefa 2 — Leitura do Board

**Dado** que existe um Board ID configurado

**Quando** iniciar a sincronização

**Então**
- o board deverá ser localizado através da API do Trello.

---

## tarefa 3 — Leitura das listas

**Dado** que o board foi localizado

**Quando** consultar suas listas

**Então**
- todas as listas deverão ser recuperadas.

---

## tarefa 4 — Leitura dos cartões

**Dado** que existem cartões no board

**Quando** executar a sincronização

**Então**
- todos os cartões deverão ser recuperados e associados às suas respectivas listas.

---

## tarefa 5 — Atualização da base

**Dado** que os cartões foram processados

**Quando** comparar com os registros existentes

**Então**
- cartões novos deverão ser inseridos;
- cartões existentes deverão ser atualizados.

---

## tarefa 6 — Atualização da planilha

**Dado** que a sincronização foi concluída

**Quando** finalizar o processamento

**Então**
- a planilha deverá refletir as informações mais recentes dos cartões.

---

# Tarefas Técnicas

## Integração

- [ ] Configurar autenticação na API do Trello.
- [ ] Ler o Board ID da configuração.
- [ ] Implementar consulta das listas do board.
- [ ] Implementar consulta dos cartões.

---

## Processamento

- [ ] Relacionar cartões às listas.
- [ ] Normalizar os dados.
- [ ] Identificar novos registros.
- [ ] Identificar registros existentes.
- [ ] Atualizar os dados sincronizados.

---

## Persistência

- [ ] Atualizar a base de dados.
- [ ] Gerar ou atualizar a planilha Excel.

---

## Agendamento

- [ ] Configurar execução automática a cada 60 minutos.
- [ ] Registrar logs da execução.
- [ ] Registrar falhas de sincronização.

---

# Definição de Pronto (Definition of Done)

- [ ] A sincronização é executada automaticamente a cada 60 minutos.
- [ ] O Board ID é obtido por configuração.
- [ ] Todas as listas do board são consultadas.
- [ ] Todos os cartões são sincronizados.
- [ ] A base de dados é atualizada corretamente.
- [ ] A planilha Excel é atualizada automaticamente.
- [ ] Logs de execução e erros são registrados.
- [ ] Os dados sincronizados podem ser utilizados por dashboards e indicadores.