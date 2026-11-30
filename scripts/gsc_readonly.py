"""Read Search Console with the user's explicit gcloud ADC configuration."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

import httpx

DEFAULT_CONFIG_DIR = Path("/home/fabio_diniz/.config/innevo-marketing/gcloud")
DEFAULT_CREDENTIALS_FILE = DEFAULT_CONFIG_DIR / "application_default_credentials.json"
DEFAULT_SITE = "sc-domain:indicadoreseconomicoshoje.com.br"
API_BASE = "https://www.googleapis.com/webmasters/v3"
DIMENSIONS = ("date", "query", "page", "country", "device", "searchAppearance")


def access_token(config_dir: Path, credentials_file: Path) -> str:
    env = {
        **os.environ,
        "CLOUDSDK_CONFIG": str(config_dir),
        "GOOGLE_APPLICATION_CREDENTIALS": str(credentials_file),
    }
    try:
        result = subprocess.run(
            ["gcloud", "auth", "application-default", "print-access-token"],
            check=True,
            capture_output=True,
            text=True,
            env=env,
        )
    except FileNotFoundError as exc:
        raise RuntimeError("gcloud não está disponível") from exc
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(f"gcloud falhou ao obter o token (código {exc.returncode})") from exc
    token = result.stdout.strip()
    if not token:
        raise RuntimeError("gcloud não forneceu um token")
    return token


def parser() -> argparse.ArgumentParser:
    command = argparse.ArgumentParser(description="Consulta de leitura ao Search Console")
    command.add_argument("--config-dir", type=Path, default=DEFAULT_CONFIG_DIR)
    command.add_argument("--credentials-file", type=Path, default=DEFAULT_CREDENTIALS_FILE)
    subcommands = command.add_subparsers(dest="action", required=True)

    sites = subcommands.add_parser("sites", help="Lista propriedades acessíveis")
    sites.add_argument("--site", help="Filtra pelo identificador exato da propriedade")

    query = subcommands.add_parser("query", help="Consulta Search Analytics")
    query.add_argument("--site", default=DEFAULT_SITE)
    query.add_argument("--start-date", required=True, type=date.fromisoformat)
    query.add_argument("--end-date", required=True, type=date.fromisoformat)
    query.add_argument("--dimensions", nargs="+", choices=DIMENSIONS, default=["date"])
    query.add_argument("--row-limit", type=int, default=1000)
    query.add_argument("--start-row", type=int, default=0)
    return command


def main(argv: list[str] | None = None) -> int:
    command = parser()
    args = command.parse_args(argv)
    if args.action == "query":
        if args.start_date > args.end_date:
            command.error("--start-date deve ser anterior ou igual a --end-date")
        if not 1 <= args.row_limit <= 25_000:
            command.error("--row-limit deve estar entre 1 e 25000")
        if args.start_row < 0:
            command.error("--start-row não pode ser negativo")

    try:
        token = access_token(args.config_dir, args.credentials_file)
        headers = {"Authorization": f"Bearer {token}"}
        with httpx.Client(timeout=30) as client:
            if args.action == "sites":
                response = client.get(f"{API_BASE}/sites", headers=headers)
            else:
                site = quote(args.site, safe="")
                response = client.post(
                    f"{API_BASE}/sites/{site}/searchAnalytics/query",
                    headers=headers,
                    json={
                        "startDate": args.start_date.isoformat(),
                        "endDate": args.end_date.isoformat(),
                        "dimensions": args.dimensions,
                        "rowLimit": args.row_limit,
                        "startRow": args.start_row,
                        "dataState": "final",
                    },
                )
            response.raise_for_status()
        data = response.json()
        if args.action == "sites" and args.site:
            sites = [
                site for site in data.get("siteEntry", []) if site.get("siteUrl") == args.site
            ]
            if not sites:
                raise RuntimeError(f"propriedade não encontrada: {args.site}")
            data = {"siteEntry": sites}
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    except (RuntimeError, httpx.HTTPError, ValueError) as exc:
        print(f"Erro ao consultar o GSC: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
