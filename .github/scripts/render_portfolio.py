"""Draws the profile README's Projects table and hours line from portfolio.json, nothing else.

portfolio.json is the one list of projects, statuses and hours; the portfolio site pulls the same file and draws its own
table from it, so both pages always say the same thing. Only text between these markers is replaced:
  <!-- projects:start --> ... <!-- projects:end -->
  <!-- hours:start --> ... <!-- hours:end -->
Stdlib only, no network. Run: python3 .github/scripts/render_portfolio.py
"""
import json, re

STATUS_LABEL = {"live": "🟢 live", "local": "📱 on my phone", "research": "🔬 research", "built": "🛠 built", "retired": "⚪ retired"}


def cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def links_md(links):
    out = [f"[{l['label']}]({l['url']})" if l.get("url") else l["label"] for l in links]
    return " · ".join(out) if out else "no public link"


def projects_md(data):
    rows = ["| Project | What it is | Proof | Status | Links |", "|---|---|---|---|---|"]
    for p in data["projects"]:
        name = f"**{p['name']}**" + (f" <sub>{p['tag']}</sub>" if p.get("tag") else "")
        rows.append(f"| {name} | {cell(p['about'])} | {cell(p['proof'])} | {STATUS_LABEL[p['status']]} | {links_md(p['links'])} |")
    key = " · ".join(f"{STATUS_LABEL[k]}: {v}" for k, v in data["statuses"].items())
    return "\n".join(rows) + f"\n\n<sub>{key}</sub>"


def hours_md(data):
    h = data["hours"]
    rows = ["| Project | ≈ Hours |", "|---|---|"] + [f"| {cell(n)} | ~{v} |" for n, v in h["rows"]]
    rows += [f"| **Aug 30 – {h['rows_through']}** | **≈ {h['rows_total']}** |",
             f"| {cell(h['since']['label'])} | **≈ {h['since']['hours']}** |", f"| **Total** | **≈ {h['total']}** |"]
    return (f"**≈ {h['total']} hours from Aug 30 to {h['through']}**, all in off-work hours.\n\n" + "\n".join(rows)
            + f"\n\n<sub>{h['how']} [Method + script]({h['method_url']}).</sub>")


GATEWAY_JSON = "https://raw.githubusercontent.com/Timothymycompc/solana-pulse-ai-agent-gateway/main/gateway.json"


def gateway():
    """The hosted Pulse addresses from the one file that owns them (gateway.json in the gateway repo). None if unread."""
    import urllib.request
    try:
        req = urllib.request.Request(GATEWAY_JSON, headers={"User-Agent": "profile-stats"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception as ex:
        print(f"gateway.json not read ({ex}); addresses left as they are")
        return None


def follow_gateway(text, gw):
    """Every old Pulse address (gateway.json 'previous') becomes the current address of the service it belonged to.
    Entries are {"url": old, "now": "solana" | "base"} (a plain string means a Solana address)."""
    for old in (gw or {}).get("previous", []):
        url, now = (old, "solana") if isinstance(old, str) else (old.get("url"), old.get("now", "solana"))
        if url and gw.get(now) and url != gw[now]:
            text = text.replace(url, gw[now])
    return text


def render(readme, data):
    for key, body in (("projects", projects_md(data)), ("hours", hours_md(data))):
        readme = re.sub(rf"<!-- {key}:start -->.*?<!-- {key}:end -->", lambda _: f"<!-- {key}:start -->\n{body}\n<!-- {key}:end -->", readme, flags=re.S)
    return readme


if __name__ == "__main__":
    gw = gateway()
    raw = open("portfolio.json").read()
    if gw and follow_gateway(raw, gw) != raw:
        raw = follow_gateway(raw, gw)
        open("portfolio.json", "w").write(raw)
        print("portfolio.json: old Pulse address replaced from gateway.json")
    data = json.loads(raw)
    bad = [p["name"] for p in data["projects"] if p["status"] not in data["statuses"]]
    if bad:
        raise SystemExit(f"unknown status on: {', '.join(bad)}")
    s = open("README.md").read()
    open("README.md", "w").write(follow_gateway(render(s, data), gw))
    print(f"{len(data['projects'])} projects, {data['hours']['total']} h")
