# Academic Flow

Sistema em desenvolvimento para apoiar a organização e o acompanhamento de atividades acadêmicas na plataforma ENIAC.

## Tecnologias

- Python
- CustomTkinter
- Playwright
- Chromium
- SQLite (biblioteca padrão do Python)

## Requisitos

- Python instalado
- Dependências instaladas no ambiente virtual
- Chromium instalado pelo Playwright

## Executar no Windows

Ative o ambiente virtual e execute:

```bat
.venv\Scripts\activate
py main.py
```

## Estrutura

```text
academic-flow/
├── main.py
├── interface/
│   └── login.py
├── automation/
│   ├── browser.py
│   └── disciplines.py
├── database/
│   └── connection.py
├── requirements.txt
└── README.md
```

## Situação atual

A interface inicial está criada. O botão de acesso abre a plataforma ENIAC pelo Playwright, mas o login ainda é manual. Isso é intencional: precisamos inspecionar o formulário real, validar os seletores e entender o fluxo de autenticação antes de automatizar o preenchimento.

A leitura das disciplinas também será implementada depois de inspecionar o HTML real da página.

## Segurança

- Não coloque senhas no código.
- Não salve credenciais em arquivos ou logs.
- Não tente contornar CAPTCHA, autenticação multifator ou controles de acesso.
- Use a automação somente para operações permitidas.
- Provas, questionários e entregas acadêmicas permanecem sob controle do estudante.
