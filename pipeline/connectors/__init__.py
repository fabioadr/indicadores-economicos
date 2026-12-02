"""Connectors package — registry of data source adapters."""

from . import (
    bcb,  # noqa: F401  — populates CONNECTORS registry
    ibge_sidra,  # noqa: F401  — populates CONNECTORS registry
)
from .base import (
    BaseConnector,
    ConnectorError,
    FetchError,
    ParseError,
    RawDataPoint,
    get_connector,
    register,
)

__all__ = [
    "BaseConnector",
    "ConnectorError",
    "FetchError",
    "ParseError",
    "RawDataPoint",
    "get_connector",
    "register",
]
