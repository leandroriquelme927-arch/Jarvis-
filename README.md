# JARVIS — Assistente pessoal

Primeira versão do projeto **JARVIS (Clebinho)**, preparada para execução pelo terminal do Android usando Python e Termux.

## V1 — O que já funciona

- Conversa básica pelo terminal.
- Comandos `/ajuda`, `/hora`, `/sobre`, `/limpar` e `/sair`.
- Nome e personalidade configuráveis.
- Código organizado para receber memória, voz, IA e ferramentas em etapas futuras.
- Testes automatizados básicos, sem bibliotecas externas.

> Esta versão ainda não usa um modelo de IA. Quando você digitar uma mensagem comum, o Jarvis responde de forma simples e informa que a integração inteligente será adicionada em uma próxima etapa.

## Executar no Android

1. Instale o Termux por uma fonte confiável, como o F-Droid ou o repositório oficial do projeto.
2. Abra o Termux e execute:

```bash
pkg update && pkg upgrade -y
pkg install python git -y
```

3. Baixe o projeto:

```bash
git clone https://github.com/leandroriquelme927-arch/Jarvis-.git
cd Jarvis-
```

4. Inicie o assistente:

```bash
python main.py
```

## Comandos disponíveis

| Comando | Ação |
| --- | --- |
| `/ajuda` | Mostra os comandos |
| `/hora` | Mostra a hora local do dispositivo |
| `/sobre` | Mostra informações da versão |
| `/limpar` | Limpa a tela do terminal |
| `/sair` | Encerra o Jarvis |

## Executar os testes

Na pasta do projeto:

```bash
python -m unittest discover -s tests -v
```

## Estrutura

```text
Jarvis-/
├── ai/                 # Integrações de IA futuras
├── config/             # Configurações
├── core/               # Núcleo e comandos
├── docs/               # Documentação e roadmap
├── memory/             # Memória futura
├── tests/              # Testes automatizados
├── tools/              # Ferramentas futuras
├── voice/              # Voz futura
├── main.py             # Ponto de entrada
└── README.md
```

## Próximas etapas

- V1.1: histórico de conversa e configurações persistentes.
- V2: reconhecimento e síntese de voz em português.
- V3: integração com um modelo de IA e memória local.
- V4: ferramentas e automações com confirmação antes de ações importantes.

## Segurança

O Jarvis não executa comandos do sistema recebidos como texto livre. Novas ferramentas deverão ter permissões claras e pedir confirmação antes de ações importantes.

## Licença

Projeto pessoal e educacional.