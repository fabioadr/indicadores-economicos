---
name: gsc-readonly
description: Consulta propriedades e dados de Search Analytics no Search Console usando a credencial pessoal do gcloud.
metadata:
  routing-file: .agents/routing.toml
model: haiku
effort: low
---

<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->

# Consultar o GSC com o ADC pessoal (somente leitura)

Use este runbook quando um agente precisar consultar a Search Console API sem
alterar o pipeline. A autenticação operacional de `gsc-collect`, `gsc-report` e
`gsc-sites` continua sendo a service account em `GSC_CREDENTIALS_PATH`.

## Acesso

Execute da raiz do repositório. O script fixa `CLOUDSDK_CONFIG` e
`GOOGLE_APPLICATION_CREDENTIALS` nos caminhos da conta Innevo, obtém o token
via gcloud e faz a chamada HTTPS. O token fica em memória e não aparece na saída.
O agente nunca deve abrir, imprimir, copiar ou registrar o JSON da credencial
ou o token.

```bash
.venv/bin/python scripts/gsc_readonly.py sites --site sc-domain:indicadoreseconomicoshoje.com.br
.venv/bin/python scripts/gsc_readonly.py query --start-date 2026-11-01 --end-date 2026-11-07 --dimensions date
```

Em 2026-11-30, o teste retornou HTTP 200 e `siteOwner` para a propriedade.
Para outras consultas, use os parâmetros `--site`, `--dimensions`, `--row-limit`
e `--start-row` do script. `query` consulta apenas dados finais. Se for necessário
usar outra conta, informe `--config-dir` e `--credentials-file` antes do subcomando.
Não use `--scopes` no gcloud: os escopos autorizados na credencial existente já
permitem `sites.list`, enquanto forçar `webmasters.readonly` foi rejeitado para
esse ADC.

Se a chamada falhar, relate o status e a causa sem expor token ou credencial.
Não execute `gcloud auth login`, `gcloud auth application-default login`,
`gsc-collect` ou mudanças no cron como parte de uma consulta manual.
