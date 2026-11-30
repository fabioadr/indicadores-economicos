# CLAUDE.md

@AGENTS.md

O `AGENTS.md` acima é a fonte única de instruções do projeto, válida para qualquer ferramenta.
Abaixo, só o que é específico do Claude Code.

## Python

Reforço da seção 1 do AGENTS.md: o interpretador é `.venv/bin/python`. Um hook (`.claude/hooks/bash_guard.py`)
bloqueia `python`, `python3`, `pip`, `pytest` e `ruff` chamados sem `.venv/bin/` e devolve o comando certo:
reexecute com a sugestão, sem investigar o ambiente. O SessionStart já informa se o venv está saudável.

## MCPs (`.mcp.json`)

- **sqlite**: use para consultar o banco (`list_tables`, `describe_table`, `read_query`) em vez de Bash.
  Alteração de dados ou schema continua sendo via migration (AGENTS.md seção 6); `write_query` só com pedido
  explícito. Se o MCP não conectar, use os fallbacks da seção 6 do AGENTS.md.
- **context7**: documentação atualizada de bibliotecas (Astro 7, Tailwind 4, python-telegram-bot, httpx etc.).

## Skills e subagentes

O comando `/<nome-da-skill>` usa `.claude/skills/` e os subagentes usam `.claude/agents/`.
Esses arquivos são gerados e versionados. As fontes, o catálogo e o comando de atualização
estão na [seção 11 de AGENTS.md](AGENTS.md#11-workflows-runbooks).

[O adaptador do Claude](.claude/routing.toml) traduz as classes `fast`, `balanced` e
`reasoning` para os aliases `haiku`, `sonnet` e `opus`. O gerador grava `model` e `effort`
no cabeçalho de cada skill e subagente. O suporte a esforço depende do modelo e configurações
da sessão podem ter precedência. Ao chamar uma skill com `/nome`, o modelo indicado vale para
o turno nas condições documentadas. Ao ativá-la automaticamente, o Claude mantém o modelo
da sessão. Consulte as referências oficiais de [modelos](https://code.claude.com/docs/en/model-config),
[skills](https://code.claude.com/docs/en/skills) e [subagentes](https://code.claude.com/docs/en/sub-agents).

## Hooks (`.claude/settings.json`)

- SessionStart: saúde do ambiente (disco montado, venv, bot, último cron) + resumo do DB.
- PreToolUse: venv obrigatório, confirmação antes de `git push`/`deploy`/`publish` (deploy na Vercel), confirmação para toda
  escrita via MCP do sqlite (alerta extra se destrutiva), lembrete do graphify em buscas.
- PostToolUse: orçamento de JS (~5KB gzipped) após `pnpm build`/`astro build`.
