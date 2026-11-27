# App Tosa

Aplicativo web instalável (PWA) para registrar banhos e tosas de pets. Foi criado para uso real no dia a dia de quem faz as tosas: abrir o app no celular, lançar o atendimento na hora e consultar o histórico de cada pet ou por data.

O backend é uma API em Django REST Framework, e a tela é feita em HTML, CSS e JavaScript puros, servida pelo próprio Django.

## Funcionalidades

- **Cadastro e login** por usuário. Cada pessoa vê apenas os próprios pets e atendimentos.
- **Pets** com nome e raça.
- **Atendimentos** com data, cobrança (plano ou avulso), serviço (banho ou banho e tosa), tipo da tosa (máquina ou tesoura), adaptador, lâmina e observações.
- **Lista em árvore:** o pet aparece uma única vez, com o total de atendimentos, e cada data mostra o que foi feito.
- **Calendário mensal** com os dias atendidos marcados, para consultar por data e lançar algo que ficou esquecido.
- **Editar e excluir** atendimentos e pets.
- **Instalável no celular** (PWA), com ícone na tela inicial e abertura em tela cheia.

## Tecnologias

- Python 3.13
- Django 6.1
- Django REST Framework 3.18 (autenticação por token)
- SQLite
- HTML, CSS e JavaScript sem frameworks
- PWA: `manifest.json` e service worker
- Hospedagem: PythonAnywhere

## Como rodar localmente

```bash
git clone https://github.com/eduardo-pessin/app-tosa.git
cd app-tosa
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux e macOS
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Abra `http://127.0.0.1:8000/` no navegador e crie uma conta na tela de login.

Para usar o painel administrativo do Django, crie um superusuário:

```bash
python manage.py createsuperuser
```

e acesse `http://127.0.0.1:8000/admin/`.

## API

A autenticação usa o cabeçalho `Authorization: Token <token>`, com o token devolvido pelo login.

| Método | Endereço | O que faz |
| --- | --- | --- |
| POST | `/api/registro/` | Cria um usuário |
| POST | `/api/login/` | Devolve o token de acesso |
| GET, POST | `/api/pets/` | Lista os pets (com os atendimentos dentro) e cria um pet |
| GET, PATCH, DELETE | `/api/pets/<id>/` | Consulta, altera ou exclui um pet |
| POST | `/api/atendimentos/` | Cria um atendimento |
| GET, PATCH, DELETE | `/api/atendimentos/<id>/` | Consulta, altera ou exclui um atendimento |

## Decisões de projeto

- **Plano ou avulso fica em cada atendimento**, e não no pet. O plano é mensal, e o mesmo pet pode vir pelo plano em um mês e avulso em outro.
- **Só banho não tem dados de tosa.** A regra é validada no modelo e repetida no serializer, porque a API não executa o `clean()` do modelo.
- **Isolamento por usuário:** todas as consultas filtram pelo usuário logado, e a API recusa lançar atendimento em pet de outra pessoa.
- **Tela sem framework:** a árvore usa o elemento `<details>` do HTML, e o calendário é desenhado em JavaScript a partir dos dados que a API já entrega.
- **Configuração de produção por variáveis de ambiente:** `SECRET_KEY` e `DEBUG`.

## Estrutura

```
app-tosa/
├── config/              # configurações e rotas do projeto Django
├── tosa/
│   ├── models.py        # Pet e Atendimento
│   ├── serializers.py   # validação e formato dos dados da API
│   ├── views.py         # endpoints da API e páginas do PWA
│   ├── urls.py
│   ├── static/tosa/     # ícones do app
│   └── templates/tosa/  # index.html, manifest.json e sw.js
├── manage.py
└── requirements.txt
```

## Próximos passos

- Testes automatizados
- Tela para alterar a senha dentro do app
- Filtro por pet e valor de cada atendimento
