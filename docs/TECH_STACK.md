# JARVIS — arquitetura multilíngue

## Princípio

O projeto pode usar mais de uma linguagem. Cada linguagem deve resolver uma necessidade concreta; não vamos adicionar tecnologias apenas para parecer mais avançado. O núcleo inicial permanece simples e executável no Android.

## Stack proposta

| Linguagem | Responsabilidade | Quando usar |
|---|---|---|
| Python | Núcleo do assistente, orquestração, memória, ferramentas e integrações | Linguagem principal da primeira versão |
| JavaScript/TypeScript | Interface web local, painel de controle e integrações de interface | Quando existir uma interface além do terminal |
| Kotlin | Integração Android nativa, permissões e serviços do sistema | Apenas se as limitações do Termux exigirem um app Android próprio |
| SQL | Consultas e estrutura de dados persistentes | SQLite primeiro; sem servidor obrigatório |
| Markdown | Documentação, conhecimento e notas do Obsidian | Desde o início |

## Regras de engenharia

1. Python é o ponto de entrada e coordena os módulos.
2. Componentes em outras linguagens comunicam-se por interfaces documentadas (HTTP local, CLI controlada ou arquivos estruturados).
3. Não executar comandos arbitrários recebidos de conversas.
4. Dependências opcionais não podem impedir o modo básico offline.
5. Toda integração deve ter testes, documentação e tratamento de falhas.
6. No Android, priorizar compatibilidade com Termux e evitar exigir um computador para a rotina básica.

## Estrutura sugerida

```text
jarvis/
├── core/           # núcleo Python
├── memory/         # memória e persistência
├── tools/          # ferramentas autorizadas
├── voice/          # fala e reconhecimento
├── interfaces/
│   └── web/        # futura interface TypeScript
├── android/        # futura integração Kotlin, se necessária
├── docs/
├── tests/
└── main.py
```

## Decisão inicial

Começar com Python + SQLite + Markdown. Introduzir TypeScript quando a interface web for implementada e Kotlin apenas se houver necessidade real de integração Android nativa. Esta é uma arquitetura evolutiva, não uma exigência para instalar todas as linguagens agora.
