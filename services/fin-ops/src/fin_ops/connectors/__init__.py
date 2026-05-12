"""Connector interfaces. Implementations are wired in at deployment time."""

from fin_ops.connectors.crm import CRMConnector
from fin_ops.connectors.market_data import MarketDataConnector
from fin_ops.connectors.object_store import ObjectStoreConnector
from fin_ops.connectors.ocr import OCRConnector

__all__ = [
    "MarketDataConnector",
    "CRMConnector",
    "OCRConnector",
    "ObjectStoreConnector",
]
