# Setup — acesso à Search Console API

Para consultas manuais de agentes com a credencial ADC pessoal do gcloud,
veja [o runbook do GSC](../../.agents/skills/gsc-readonly/SKILL.md). Esse acesso foi validado em
2026-11-30 para a propriedade do site e não substitui a service account usada
pelo pipeline e pelo cron.

Pré-requisito humano (uma vez). O pipeline **não** cria o projeto GCP nem
adiciona a service account no GSC. Sem estes passos, `gsc-collect` falha
loud com 403.

Smoke depois do código: `.venv/bin/python -m pipeline.cli gsc-sites`.

## 1. Google Cloud

1. Crie (ou reutilize) um projeto GCP só para isto.
2. APIs e serviços → **Ativar** "Search Console API"
   (`webmasters.googleapis.com`).
3. IAM e administrador → Contas de serviço → **Criar**:
   - Nome sugerido: `gsc-reader`
   - Papéis no GCP: nenhum é necessário para ler o GSC.
4. Na conta criada → Chaves → Adicionar chave → JSON.
5. Grave o arquivo em `pipeline/secrets/gsc-sa.json` (gitignored).
   Copie o `client_email` (formato `gsc-reader@…iam.gserviceaccount.com`).

## 2. Search Console — autorizar a service account

Isto **não** é o IAM do GCP. Sem este passo a API devolve 403.

1. [Search Console](https://search.google.com/search-console) → propriedade
   do site → Configurações → Usuários e permissões → **Adicionar usuário**.
2. Cole o `client_email`.
3. Permissão:
   - **Restrito** — suficiente para Performance (query/page/clicks).
   - **Total** — preferível se quisermos o relatório de IA (AI Overviews /
     AI Mode). Várias fontes dizem que Restrito esconde essa superfície.

## 3. `siteUrl` — tem que bater exatamente

No GSC, abra a propriedade e copie o identificador:

| Tipo | Valor em `GSC_SITE_URL` | Nota |
|---|---|---|
| Domínio | `sc-domain:indicadoreseconomicoshoje.com.br` | **Preferível**: cobre apex e www |
| Prefixo | `https://indicadoreseconomicoshoje.com.br/` | Barra final conta |

Os dumps manuais em `Consultas.csv` / `Páginas.csv` misturam apex e www.
Propriedade de domínio elimina essa diluição na coleta.

## 4. `.env`

Em `pipeline/.env` (nunca commitar):

```
GSC_SITE_URL=sc-domain:indicadoreseconomicoshoje.com.br
GSC_CREDENTIALS_PATH=./pipeline/secrets/gsc-sa.json
```

## 5. Smoke

```bash
.venv/bin/python -m pipeline.cli migrate
.venv/bin/python -m pipeline.cli gsc-sites
```

`gsc-sites` deve listar a propriedade com `siteFullUser` ou
`siteRestrictedUser`. Depois:

```bash
.venv/bin/python -m pipeline.cli gsc-collect          # últimos ~7 dias
.venv/bin/python -m pipeline.cli gsc-collect --backfill  # 16 meses, primeira vez
.venv/bin/python -m pipeline.cli gsc-report
```

Atraso típico dos dados: 2–3 dias. `dataState=final` (padrão do coletor).

## Cadência

Cron semanal (segunda 08:00) via `scripts/install_cron.sh`: `gsc-collect`
e, se ok, `gsc-report`. Não dispara `build`/`deploy`. Dados ficam no SQLite
versionado `data/indicadores.db`, nas tabelas `gsc_*_daily` e `gsc_sync_log`.
O GA4 compartilha esse banco e tem um [procedimento próprio de atualização](../ga/SETUP.md).

## Envio do sitemap editorial

Depois de verificar a publicação, use o comando abaixo com os caminhos das peças
publicadas no mesmo deploy. O script consulta apenas o sitemap de produção e envia
o índice `sitemap-index.xml` para a propriedade de domínio do site.

```bash
.venv/bin/python scripts/gsc_submit_sitemap.py --article /artigos/inpc-outubro-2026-desacelera/ --article /artigos/por-que-a-compra-do-mes-pode-subir-mais-que-o-ipca/
```

O envio usa o ADC pessoal da Innevo. A API exige o escopo
`https://www.googleapis.com/auth/webmasters`. Registre a resposta no fechamento.
Se a API devolver `ACCESS_TOKEN_SCOPE_INSUFFICIENT`, o responsável pela propriedade
pode enviar `sitemap-index.xml` no [relatório de Sitemaps da interface](https://search.google.com/search-console/sitemaps?resource_id=sc-domain%3Aindicadoreseconomicoshoje.com.br).
Para solicitações pontuais de indexação, use a Inspeção de URL do Search Console.
A decisão e o prazo de rastreamento e indexação cabem ao Google.
[API de envio de sitemap](https://developers.google.com/webmaster-tools/v1/sitemaps/submit) · [Orientação sobre rastreamento](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)
