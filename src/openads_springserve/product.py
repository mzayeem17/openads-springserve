"""The OpenAds SpringServe product: its connectors, tools and server instructions."""

from __future__ import annotations

import os

from openads_core.cache import ReportCache
from openads_core.config import Settings
from openads_core.connectors.base import Connector
from openads_core.model import Platform
from openads_core.product import Product

from openads_springserve import __version__, tools
from openads_springserve.demo import demo_factory

INSTRUCTIONS = """\
OpenAds SpringServe answers ad-ops questions about a SpringServe account (web video and CTV):
reports in SpringServe's own names, supply → demand waterfalls, demand partner and demand tag
scorecards, CTV pod health, VAST errors, revenue drops, and guarded pause / waterfall changes.
SpringServe allows 10 report calls a minute (3 for domain or app-bundle reports): OpenAds queues
and caches, so prefer one broad report over many narrow ones.
"""


def live_factory(settings: Settings, cache: ReportCache) -> list[Connector]:
    from openads_springserve.connector import DEFAULT_BASE_URL, SpringServeConnector

    return [
        SpringServeConnector(
            email=os.environ.get("SPRINGSERVE_EMAIL", ""),
            password=os.environ.get("SPRINGSERVE_PASSWORD", ""),
            base_url=os.environ.get("SPRINGSERVE_BASE_URL") or DEFAULT_BASE_URL,
            account_name=os.environ.get("SPRINGSERVE_ACCOUNT_NAME") or "SpringServe",
            timezone=os.environ.get("SPRINGSERVE_TIMEZONE") or "America/New_York",
            cache=cache,
        )
    ]


PRODUCT = Product(
    name="openads-springserve",
    title="OpenAds SpringServe",
    version=__version__,
    platforms=(Platform.SPRINGSERVE,),
    env_prefix="OPENADS_SPRINGSERVE",
    instructions=INSTRUCTIONS,
    connectors={"demo": demo_factory, "live": live_factory},
    tools=(tools.build,),
)
