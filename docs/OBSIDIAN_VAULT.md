# Obsidian — base de conhecimento do JARVIS

## Objetivo

Usar um cofre Obsidian em Markdown como documentação viva do projeto: decisões, arquitetura, tarefas, pesquisas, testes e diário de desenvolvimento. O cofre não deve guardar senhas, tokens, chaves de API ou dados pessoais sensíveis.

## Estrutura recomendada do cofre

```text
JARVIS-Vault/
├── 00-Inicio/
│   └── Painel.md
├── 01-Arquitetura/
│   ├── Visao-Geral.md
│   ├── Stack-Tecnologica.md
│   └── Decisoes.md
├── 02-Modulos/
│   ├── Nucleo.md
│   ├── Memoria.md
│   ├── Voz.md
│   └── Ferramentas.md
├── 03-Pesquisa/
│   ├── Modelos-Locais.md
│   ├── Voz-Portugues.md
│   └── Integracoes.md
├── 04-Planejamento/
│   ├── Roadmap.md
│   └── Backlog.md
├── 05-Testes/
│   └── Registro-de-Testes.md
└── 06-Diario/
```

## Painel inicial

O arquivo `00-Inicio/Painel.md` deve conter links para o roadmap, decisões, tarefas em andamento e últimos registros:

- [[04-Planejamento/Roadmap]]
- [[04-Planejamento/Backlog]]
- [[01-Arquitetura/Decisoes]]
- [[05-Testes/Registro-de-Testes]]

## Fluxo de trabalho

1. Registrar uma ideia ou pesquisa em `03-Pesquisa`.
2. Avaliar compatibilidade, custo, funcionamento offline, segurança e manutenção.
3. Registrar decisões aprovadas em `01-Arquitetura/Decisoes`.
4. Criar tarefas pequenas no backlog.
5. Implementar no repositório GitHub.
6. Registrar resultados e testes no cofre.
7. Manter documentação essencial do repositório também em `docs/`, para que ela continue disponível sem o Obsidian.

## Relação com o GitHub

- O diretório `docs/` do repositório guarda documentação oficial e versionada.
- O cofre Obsidian pode conter notas pessoais de pesquisa e links para os documentos do repositório.
- Se o usuário optar por guardar o cofre dentro do repositório, sincronizar somente notas Markdown selecionadas; excluir configurações locais, cache e qualquer segredo.
- Não presumir que o assistente tem acesso direto ao cofre: a integração depende de uma pasta/arquivo compartilhado ou de um conector autorizado.

## Estado da integração

Esta documentação prepara o uso do Obsidian, mas não afirma que o aplicativo ou o cofre já estejam conectados ao assistente. A conexão real deve ser configurada e testada no dispositivo do usuário.
