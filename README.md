# Agenda Pessoal

API e página web, feitas com Django, para cadastrar compromissos com data e horário. A página avisa quando chega o dia e a hora de cada compromisso.

## Como rodar

1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python manage.py migrate`
5. `python manage.py runserver`

Depois, acesse http://127.0.0.1:8000/

## Admin

Endereço: http://127.0.0.1:8000/admin/

- Usuário: Gustavo
- Senha: pipusquaqui123456789

## Banco de dados

O arquivo `db.sqlite3` está incluído no repositório, com compromissos de teste já cadastrados.

## Rotas da API

| Método | URL | Descrição | Respostas |
|--------|-----|-----------|-----------|
| GET | `/api/compromissos/` | Lista os compromissos | 200 |
| POST | `/api/compromissos/` | Cadastra um compromisso | 201, 400 |
| GET | `/api/compromissos/<id>/` | Busca um compromisso | 200, 404 |
| PUT | `/api/compromissos/<id>/` | Altera um compromisso | 200, 400, 404 |
| DELETE | `/api/compromissos/<id>/` | Exclui um compromisso | 204, 404 |
