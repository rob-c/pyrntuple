"""Compatibility shim forwarding to :mod:`pyrootfile.rntuple.envelope`."""

from __future__ import annotations

import importlib
import sys

sys.modules[__name__] = importlib.import_module("pyrootfile.rntuple.envelope")
