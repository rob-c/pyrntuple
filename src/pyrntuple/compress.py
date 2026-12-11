"""Compatibility shim forwarding to :mod:`pyrootfile.rntuple.compress`."""

from __future__ import annotations

import importlib
import sys

sys.modules[__name__] = importlib.import_module("pyrootfile.rntuple.compress")
