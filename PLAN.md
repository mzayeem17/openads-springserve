# Plan — OpenAds SpringServe

Split out of the original `openads` repo on 2026-12-06. Shared pieces (model, guard, demo world, revenue analysis, server kit) live in `openads-core`.

## P0.5 SpringServe Copilot (done)

| Sub-point | Built as |
| --- | --- |
| Native reporting with rate limits and cache | `connector.py` (`SpringServeConnector`), `ss_report` |
| Supply → demand map | `ss_supply_demand_map` |
| Demand partner / tag scorecard | `ss_demand_scorecard` |
| Pod and router health | `ss_pod_performance` |
| VAST error triage | `ss_vast_errors` (IAB codes from `openads_core.analysis.vast_codes`) |
| Guarded waterfall edits | `ss_update_demand_priorities`, `pause_or_resume` |

## Next

- Live writes (pause, reorder) through the write guard, once a test account is available.
- Confirm whether report `end_date` is inclusive with a live account.
- SpringServe parts of P0.2 Discrepancy Reconciler, P0.4 Delivery Doctor, P0.6 Floor Lab and P0.7 alerts, as the core build order reaches them.
