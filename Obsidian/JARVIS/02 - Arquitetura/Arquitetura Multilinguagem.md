# Arquitetura multilinguagem

## Mapa de responsabilidades

- **Python:** núcleo do assistente, roteamento de comandos, provedores de IA, memória, ferramentas e adaptadores de voz.
- **SQL / SQLite:** persistência local, índices e migrações de memória.
- **TypeScript / JavaScript:** futura interface web ou painel, caso a interface gráfica seja aprovada.
- **HTML / CSS:** apresentação da interface web.
- **PowerShell:** scripts auxiliares de instalação e manutenção no Windows.
- **Rust:** somente se medições demonstrarem gargalo que justifique código nativo.

## Integração

O núcleo Python deve continuar sendo a fonte das regras de negócio. Interfaces adicionais devem usar contratos documentados e dados validados. Não duplicar regras no frontend.

## Referência

Ver também: [[../../docs/MULTI_LANGUAGE_ARCHITECTURE|Arquitetura multilinguagem no repositório]].
