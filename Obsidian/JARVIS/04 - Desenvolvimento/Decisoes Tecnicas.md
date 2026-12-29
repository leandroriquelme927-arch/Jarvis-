# Decisões técnicas

Registre aqui decisões que afetam a arquitetura. Para cada decisão, explique contexto, alternativas, escolha e consequências.

## Decisão inicial — núcleo Python

- **Estado:** adotada como direção inicial.
- **Contexto:** o projeto já possui uma primeira versão em Python e precisa continuar acessível no Android/Termux.
- **Escolha:** manter Python como núcleo e permitir outras linguagens apenas em componentes com fronteiras claras.
- **Consequências:** reduz reescrita desnecessária e permite adicionar UI, scripts ou componentes nativos no futuro.

## Próximas decisões pendentes

- Interface de provedor de IA local/online.
- Esquema e política de retenção da memória SQLite.
- Interfaces de reconhecimento e síntese de voz.
- Catálogo de ferramentas e níveis de permissão.
