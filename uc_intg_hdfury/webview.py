"""
HDFury web view entity (opt-in, Remote firmware 2.14.0+).

:copyright: (c) 2026 by Meir Miyara.
:license: MPL-2.0, see LICENSE for more details.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ucapi import webview
from ucapi_framework import WebViewEntity

if TYPE_CHECKING:
    from uc_intg_hdfury.config import HDFuryConfig
    from uc_intg_hdfury.device import HDFuryDevice


def create_webview(config: HDFuryConfig, device: HDFuryDevice) -> list[WebViewEntity]:
    """Create the device web UI view when enabled in setup."""
    if not config.use_webview:
        return []
    return [
        WebViewEntity(
            f"webview.{config.identifier}.ui",
            f"{config.name} Web UI",
            options={webview.Options.URL: f"http://{config.address}"},
            icon="uc:globe",
        )
    ]
