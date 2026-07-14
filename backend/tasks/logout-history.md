# História: Implementação de Logout e Validação de Autenticação por JWT

## História de Usuário

**Como** usuário autenticado,

**Quero** poder encerrar minha sessão através de um botão de logout e ter todas as requisições protegidas por validação do token JWT,

**Para que** apenas usuários autenticados consigam acessar os recursos do sistema e a sessão seja encerrada de forma segura.

---

# Regras de Negócio

## Frontend

- Deve existir um botão de **Logout** visível para usuários autenticados.
- Ao clicar no botão de logout:
  - Remover o token JWT armazenado no `localStorage`.
  - Limpar qualquer informação de autenticação armazenada no navegador.
  - Redirecionar o usuário para a tela de login.
- Após realizar logout, o usuário não deve conseguir acessar páginas protegidas sem realizar uma nova autenticação.
- Caso o token seja inválido ou expirado durante uma requisição à API, o frontend deve remover automaticamente o token armazenado e redirecionar o usuário para a tela de login.

---

## Backend

- Todas as rotas protegidas da API devem validar a autenticação do usuário antes de executar qualquer operação.
- A validação deve verificar:
  - Existência do header `Authorization`.
  - Formato `Bearer <token>`.
  - Validade da assinatura do token JWT.
  - Expiração do token.
- Caso qualquer validação falhe, a API deve retornar:
  - **HTTP 401 Unauthorized**
  - Mensagem informando que o usuário não está autenticado ou que o token é inválido/expirado.
- Apenas usuários com token válido poderão acessar os endpoints protegidos.

---

# Critérios de Aceitação

## Cenário 1 — Logout

**Dado** que o usuário está autenticado

**Quando** clicar no botão de Logout

**Então**
- O token deve ser removido do `localStorage`;
- A sessão local deve ser encerrada;
- O usuário deve ser redirecionado para a tela de login.

---

## Cenário 2 — Acesso com token válido

**Dado** que o usuário possui um token JWT válido

**Quando** realizar uma requisição para uma rota protegida

**Então**
- A API deve permitir o acesso;
- A operação deve ser executada normalmente.

---

## Cenário 3 — Token expirado

**Dado** que o token JWT expirou

**Quando** o usuário realizar uma requisição

**Então**
- A API deve retornar **401 Unauthorized**;
- O frontend deve remover o token armazenado;
- O usuário deve ser redirecionado para a tela de login.

---

## Cenário 4 — Token inválido

**Dado** que o token foi alterado ou é inválido

**Quando** o usuário acessar uma rota protegida

**Então**
- A API deve retornar **401 Unauthorized**;
- Nenhum dado protegido deve ser retornado.

---

## Cenário 5 — Usuário não autenticado

**Dado** que não existe token armazenado

**Quando** o usuário tentar acessar uma página protegida

**Então**
- O frontend deve impedir o acesso;
- O usuário deve ser redirecionado para a tela de login.

---

# Tarefas Técnicas

## Frontend

- [ ] Criar botão de Logout.
- [ ] Remover o token JWT do `localStorage`.
- [ ] Limpar informações da sessão local.
- [ ] Redirecionar o usuário para `/login`.
- [ ] Implementar proteção de rotas privadas.
- [ ] Implementar tratamento global para respostas **401 Unauthorized**, realizando logout automático.

---

## Backend

- [ ] Criar middleware ou decorator para validação do JWT.
- [ ] Validar a existência do header `Authorization`.
- [ ] Validar o formato `Bearer`.
- [ ] Validar a assinatura do JWT.
- [ ] Validar a expiração do token.
- [ ] Aplicar a autenticação em todos os endpoints protegidos.
- [ ] Retornar **401 Unauthorized** quando a autenticação falhar.

---

# Definição de Pronto (Definition of Done)

- [ ] Botão de logout implementado.
- [ ] Logout remove corretamente o token do `localStorage`.
- [ ] Usuário é redirecionado para a tela de login após logout.
- [ ] Todas as rotas protegidas exigem autenticação.
- [ ] Tokens inválidos ou expirados retornam **401 Unauthorized**.
- [ ] Frontend trata automaticamente respostas **401**, limpando a sessão e redirecionando o usuário.
- [ ] Usuários autenticados conseguem acessar normalmente os recursos protegidos.