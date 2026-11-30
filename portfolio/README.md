# Portfolio extension

Send normalized, trusted Chatwoot webhook payloads to route() after authenticating their origin. The fixture uses a scoped order lookup and process-local deduplication. Actions are returned to the caller without making Chatwoot API writes.

Run from the repository root: `python portfolio/order_handoff.py`

Upstream: https://github.com/chatwoot/chatwoot

Baseline: `b0d70aa345480cf0794245c187e87cc8e50bb7de`
