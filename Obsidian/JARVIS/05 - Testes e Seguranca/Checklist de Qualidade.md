# Checklist de qualidade

## Antes de integrar uma alteração

- [ ] O comportamento esperado está documentado.
- [ ] Os testes existentes continuam passando.
- [ ] Foram adicionados testes para novos caminhos e erros.
- [ ] Dependências e licenças foram avaliadas.
- [ ] Não há segredos, tokens ou dados pessoais no diff.
- [ ] Entradas externas são validadas.
- [ ] Ações importantes exigem confirmação.
- [ ] Falhas de rede, áudio ou provedor têm fallback.
- [ ] Android/Termux e Windows foram considerados.
- [ ] A documentação do repositório e do Obsidian foi atualizada.

## Segurança

- [ ] Nenhuma execução arbitrária de shell.
- [ ] Ferramentas seguem lista de permissões.
- [ ] Logs não registram segredos nem conteúdo desnecessário.
- [ ] Memórias podem ser consultadas e apagadas pelo usuário.
