# 05: Automação com Playwright

![Playwright E2E Tests](https://github.com/Alexsandro-coder/qa-portfolio/actions/workflows/playwright.yml/badge.svg)

Suíte de testes automatizados End-to-End (E2E) para a aplicação web **[SauceDemo](https://www.saucedemo.com/)**, desenvolvida em **Python** com **Playwright**, **Pytest** e o padrão de projeto **Page Object Model (POM)**.

Os cenários automatizados dão cobertura aos fluxos críticos mapeados na documentação funcional do projeto (`02-documentacao/roteiro_de_teste/`).

---

## Tecnologias e Boas Práticas

* **Python 3.14+ & Pytest:** Estruturação da suíte, *fixtures* reutilizáveis (`conftest.py`), *Data-Driven Testing* com `@pytest.mark.parametrize` e geração automática de relatório HTML (`pytest-html`).
* **Playwright (Sync API):** Automação de navegador com *auto-waiting* nativo, captura automática de *screenshots*/*traces* em falha e seletores resilientes baseados em atributos `data-test`.
* **Page Object Model (POM):** Separação entre mapeamento de elementos/ações (`pages/`) e regras de validação (`tests/`), utilizando herança a partir de `BasePage`.
* **CI/CD com GitHub Actions:** Execução contínua automatizada em ambiente Linux (`ubuntu-latest`) a cada *push* ou *pull request* no módulo.

---

## Estrutura do Módulo

```text
05-automacao-playwright/
├── evidencias/
│   ├── execucao-pytest.png     # Evidência da execução no terminal
│   └── report.html             # Relatório visual autocontido gerado pelo pytest-html
├── pages/
│   ├── __init__.py             # Exportação centralizada dos Page Objects
│   ├── base_page.py            # Classe base com seletores compartilhados (title, error_alert)
│   ├── login_page.py           # Mapeamento e ações da tela de autenticação
│   ├── inventory_page.py       # Mapeamento, filtros de ordenação e ações do catálogo
│   ├── cart_page.py            # Mapeamento e ações do carrinho de compras
│   └── checkout_page.py        # Mapeamento e ações das etapas de checkout
├── tests/
│   ├── conftest.py             # Fixture de sessão autenticada (login_page_success)
│   ├── test_load_page.py       # Smoke test de carregamento da aplicação
│   ├── test_login.py           # Testes de autenticação
│   ├── test_inventory.py       # Testes de ordenação e regras do catálogo
│   ├── test_cart.py            # Testes de manipulação do carrinho
│   └── test_checkout.py        # Testes E2E, cancelamento e validação de campos no checkout
├── pytest.ini                  # Configuração de pythonpath, flags de falha e relatório HTML
├── requirements.txt            # Dependências do ambiente virtual
└── README.md
```

---

## Cobertura e Rastreabilidade (11 Testes)

| Arquivo de Teste | Função de Teste | ID Roteiro | Cenário Validado |
| :--- | :--- | :---: | :--- |
| `test_load_page.py` | `test_load_saucedemo` | Smoke | Carregamento inicial da página de login |
| `test_login.py` | `test_login_success` | `VF-01` | Login com credenciais válidas (`standard_user`) |
| `test_login.py` | `test_login_locked_user` | `VF-04` | Bloqueio de acesso para usuário bloqueado (`locked_out_user`) |
| `test_inventory.py` | `test_sort_products_by_price_low_to_high` | `VF-10` | Ordenação do catálogo por menor preço (*Low to High*) |
| `test_cart.py` | `test_add_item_to_cart` | `VF-15` | Adição de produto ao carrinho e validação do contador (badge) |
| `test_cart.py` | `test_remove_item_from_cart` | `VF-16` | Remoção de produto e validação do estado vazio |
| `test_checkout.py` | `test_cancel_checkout_returns_to_cart` | `VF-22` | Cancelamento no checkout e retorno ao carrinho mantendo os itens |
| `test_checkout.py` | `test_complete_checkout_success` | `VF-23`, `VF-27`, `VF-28` | Fluxo completo de compra até a tela de confirmação do pedido |
| `test_checkout.py` | `test_checkout_required_fields_validation` (3 casos) | `VF-24`, `VF-25`, `VF-26` | Validação parametrizada de campos obrigatórios (`First Name`, `Last Name`, `Postal Code`) |

---

## Como Executar Localmente

1. **Acesse a pasta do módulo:**
   ```bash
   cd 05-automacao-playwright
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .\.venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```

3. **Instale as dependências e o navegador Chromium:**
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

4. **Execute os testes:**
   ```bash
   # Execução padrão (configurada no pytest.ini com relatório HTML e captura em falha):
   pytest

   # Modo visual (acompanhando no navegador):
   pytest --headed --slowmo 300
   ```

---

## Evidências de Execução

* **Relatório HTML interativo:** `evidencias/report.html`
* **Execução no terminal:**

![Execução dos testes automatizados com Pytest e Playwright](evidencias/execucao-pytest.png)