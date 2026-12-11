"""Compatibility shim: ``pyrntuple`` has been merged into ``pyrootfile.rntuple``."""

from __future__ import annotations

import warnings

from pyrootfile import rntuple as _rntuple
from pyrootfile.rntuple import (
    FormatError,
    Jagged,
    Key,
    RField,
    RNTuple,
    Source,
    UnsupportedFeatureError,
    convert,
    locate,
    open,
    read,
)

warnings.warn(
    "pyrntuple is deprecated and has moved to pyrootfile.rntuple; "
    "depend on pyrootfile>=2.0.0 instead.",
    DeprecationWarning,
    stacklevel=2,
)

__all__ = [
    "FormatError",
    "Jagged",
    "Key",
    "RField",
    "RNTuple",
    "Source",
    "UnsupportedFeatureError",
    "convert",
    "locate",
    "open",
    "read",
]


def __getattr__(name: str) -> object:
    return getattr(_rntuple, name)
