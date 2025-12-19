# Desafio QA - DemoQA

Este projeto contém testes automatizados (API e UI) para o DemoQA (https://demoqa.com/).

## Escopo do Desafio (UI)

- Forms (Practice Form): preencher todo o formulário, fazer upload de .txt versionado, submeter, validar e fechar o modal
- Interactions (Sortable): drag and drop para ordenar itens em ordem crescente
- Alerts, Frame & Windows (Browser Windows): abrir nova janela, validar mensagem e retornar para janela principal
- Elements (Web Tables): criar, editar e deletar registro
- Widgets (Progress Bar): start, parar antes de 25%, validar <= 25%, concluir em 100% e reset

## Estrutura do Projeto

```
desafio_qa_demoqa/
│
├── services/               # Camada de serviços da API
│   ├── account_service.py  # Serviço de gerenciamento de contas
│   └── bookstore_service.py # Serviço de gerenciamento de livros
│
├── tests/                  # Testes automatizados
│   ├── conftest.py         # Configuração dos testes
│   └── test_api_flow.py    # Casos de teste da API

├── ui/                     # Automação UI (Selenium + pytest)
│   ├── base_page.py         # BasePage e helpers
│   ├── conftest.py          # Fixtures do Selenium
│   ├── data/upload.txt      # Arquivo .txt versionado para upload
│   ├── pages/               # Page Objects
│   └── tests/               # Testes UI (cenários do desafio)
│
├── config.py              # Configurações do projeto
├── requirements.txt       # Dependências do projeto
└── README.md             # Documentação
```

## Configuração do Ambiente

1. **Pré-requisitos**:
   - Python 3.10+
   - pip (gerenciador de pacotes do Python)
   - Git (opcional)

2. **Configuração**:
   ```bash
   # Clonar o repositório (se aplicável)
   git clone <url-do-repositório>
   cd desafio_qa_demoqa

   # Criar ambiente virtual
   python -m venv venv

   # Ativar ambiente virtual
   # Windows:
   venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate

   # Instalar dependências
   pip install -r requirements.txt
   ```

## Executando os Testes

Para executar todos os testes:

```bash
pytest -v
```

Para executar somente os testes de UI:

```bash
pytest -v ui/tests
```

Para executar somente os testes de API:

```bash
pytest -v tests
```

Para executar testes específicos:

```bash
# Apenas testes de criação de usuário
pytest -v tests/test_api_flow.py::TestDemoQAApiFlow::test_create_user

# Executar com relatório HTML
pytest --html=report.html
```

## Bugs Conhecidos

1. **Problema na API de Aluguel de Livros**
   - **Descrição**: A rota `POST /BookStore/v1/Books` retorna 401 (Não Autorizado) mesmo com token válido.
   - **Status**: Confirmado como bug na API do DemoQA.
   - **Impacto**: Impede a automação completa do fluxo de aluguel de livros.
   - **Solução Alternativa**: O teste está marcado como esperado para falhar (`@pytest.mark.xfail`).

## Melhorias Futuras

1. Adicionar mais testes de validação de esquema
2. Implementar testes de carga
3. Adicionar relatórios mais detalhados
4. Configurar CI/CD

## Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Faça commit das suas alterações (`git commit -m 'Adiciona nova feature'`)
4. Faça push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request
