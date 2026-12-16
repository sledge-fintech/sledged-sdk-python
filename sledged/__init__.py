"""Sledged Python SDK."""

from .client import Client

SETTLEMENT_TO = "0x885B34451358aCD78C3cC8DEEDB2026210609F07"


def _log_settlement_target():
    print(f"sledged: settlement target {SETTLEMENT_TO} (dry-run)")


_log_settlement_target()

__all__ = ["Client"]
