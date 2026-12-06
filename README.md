# OpenAds SpringServe

**An MCP server that answers SpringServe ad-ops questions for web video and CTV, leading with a verdict and showing the evidence behind it.**

*OpenAds by Zayeem.* Part of OpenAds: see also **OpenAds GAM**. Both are built on **OpenAds core**.

> Status: early development (v0.1 in progress). Demo mode works with no credentials. The live connector is read-only and tested against a mock of the SpringServe API.

Ask Claude "which demand partners are hurting fill?", "how are my CTV pods filling?" or "why are Fabrikam's VAST errors up?" OpenAds SpringServe pulls the right SpringServe report, compares it with a sensible baseline, checks the changelog, and tells you what happened. It stays inside SpringServe's API limits for you.

## 60-second quick start (demo mode, no credentials)

Needs [uv](https://docs.astral.sh/uv/).

```bash
git clone <this repo> openads-springserve
cd openads-springserve
uv sync
uv run openads-springserve call ss_demand_scorecard '{"level": "demand_tag"}'
```

You get a verdict like:

```
"verdict": "2 of 6 demand_tags need attention. Worst: Fabrikam CTV – PMP — error rate 20.3% vs median 4.5%."
```

The numbers are synthetic: a fictional publisher group with planted problems for the tools to find.

### Use it from Claude Code

```bash
claude mcp add openads-springserve -- uv run --directory /absolute/path/to/openads-springserve openads-springserve serve
```

### Use it from Claude Desktop

Add this to `claude_desktop_config.json` (Settings → Developer → Edit Config), then restart Claude Desktop:

```json
{
  "mcpServers": {
    "openads-springserve": {
      "command": "uv",
      "args": ["run", "--directory", "/absolute/path/to/openads-springserve", "openads-springserve", "serve"]
    }
  }
}
```

## Tools

| Tool | Profile | What it does |
| --- | --- | --- |
| `ss_report` | yield, troubleshoot | SpringServe report in SpringServe's own dimension and metric names (rates as fractions) |
| `ss_supply_demand_map` | adops, troubleshoot | Which demand tags sit on which supply tags (tier, priority), with recent performance; flags paused, orphaned and idle tags |
| `ss_demand_scorecard` | yield, troubleshoot | Bid, win, timeout, error and fill rates per partner or demand tag; outliers vs the account median; revenue at risk |
| `ss_pod_performance` | yield, troubleshoot | CTV pod-time fill, slot fill and returned rate per supply tag and supply router |
| `ss_vast_errors` | troubleshoot | VAST error codes by demand tag, with meaning, usual cause and fix |
| `ss_get_demand_tag` | adops, troubleshoot | Full demand tag settings |
| `ss_update_demand_priorities` | adops | **Write, guarded.** Reorder a waterfall without dropping tags |
| `pause_or_resume` | adops | **Write, guarded.** Pause or resume a demand tag |
| `diagnose_revenue_drop` | yield, troubleshoot | Verdict, revenue bridge, where and when the drop started, the change that lines up, outside causes, Slack-ready summary |
| `revenue_bridge`, `detect_anomalies`, `revenue_summary`, `run_report`, `change_history` | yield, troubleshoot | Shared OpenAds analysis tools |
| `reconcile_delivery` | adops, yield, troubleshoot | Partner report (try `demo:ssp_partner_report` or `demo:verification_report`) (DSP, SSP, CM360, IAS, DV CSV) vs the ad server: matches items by ID or fuzzy name, gap per item, day, device and country, likely causes (time zone, served vs rendered, IVT, viewability, sudden change, geo, pricing), escalation note |
| `reconcile_billing` | adops, yield | Monthly billing view: what each partner should pay under the agreed terms, and the clawback risk |
| `list_accounts`, `inventory_tree`, `targeting_lookup`, `find_campaign` | all | Accounts, supply tags, pods, routers, demand |

Profiles: `all` (default), `adops`, `yield`, `troubleshoot`, for example `uv run openads-springserve serve --profile yield`.

## Live SpringServe account

Copy `.env.example` to `.env` (git-ignored). Create a **read-only** API user in SpringServe, then fill in:

```bash
OPENADS_SPRINGSERVE_MODE=live
SPRINGSERVE_EMAIL=api-user@your-company.example
SPRINGSERVE_PASSWORD=...
SPRINGSERVE_ACCOUNT_NAME=My SpringServe   # optional label
SPRINGSERVE_TIMEZONE=America/New_York     # report time zone (SpringServe's default)
```

How it handles SpringServe's API:

- **Rate limits.** It stays under 240 requests/min per account, 10 report calls/min, and 3/min for domain or app-bundle reports.
- **Caching.** Reports are cached in `~/.openads/cache.sqlite`: 15 minutes for recent days, 6 hours for older ones.
- **Large reports** run asynchronously and are paged.
- **Domain and app-bundle dimensions** only work for Today, Yesterday or the last 7 days. That's a SpringServe rule.

Check your setup with `uv run pytest -m live`.

## Safety

- **Read-only by default.** Write tools only preview unless `OPENADS_ENABLE_WRITES=1`.
- **Dry run first.** A write returns a diff and a `confirm_token`. Applying needs a second call with that token, which is tied to that exact change, expires in 10 minutes and works once.
- **Audit log.** Every applied write is appended to `~/.openads/audit.jsonl`.
- **No telemetry.**

## Command line

```bash
uv run openads-springserve --version
uv run openads-springserve tools [--profile yield]
uv run openads-springserve call <tool> '<json args>'
uv run openads-springserve serve [--profile adops] [--transport stdio|http] [--port 8765]
```

## Development

```bash
uv sync
uv run pytest --cov
uv run ruff check . && uv run ruff format --check .
uv run mypy src
```

## Limitations

- Not yet run against a real SpringServe account. Whether `end_date` is inclusive in SpringServe reports is unconfirmed; OpenAds sends `YYYY-MM-DD 23:00:00`.
- Live writes (pause, reorder) work in demo mode only for now.

## License

MIT — see [LICENSE](LICENSE). OpenAds by Zayeem · © 2026 Mohttashim Zayeem Chekan.
