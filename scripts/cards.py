"""Builds profile/*.svg from the GitHub API. Standard library only."""
import json, os, urllib.request
from datetime import date, datetime, timedelta, timezone
from html import escape

BG, LINE, CYAN, BLUE, TEXT, MUTED = "#0B1630", "#1E3358", "#22D3EE", "#3B82F6", "#E6EDF7", "#8FA3C0"
SHADES = [CYAN, BLUE, "#7DD3FC", "#1D4ED8", "#A5B4CF", "#475A7D"]
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def api(query, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        body = json.load(res)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]["user"]


def fetch(login):
    repos, langs, cursor = 0, {}, None
    while True:
        r = api("""query($login:String!,$cursor:String){user(login:$login){
          repositories(first:100,after:$cursor,ownerAffiliations:OWNER,privacy:PUBLIC){
            totalCount pageInfo{hasNextPage endCursor}
            nodes{isFork languages(first:20){edges{size node{name}}}}}}}""",
            login=login, cursor=cursor)["repositories"]
        repos = r["totalCount"]
        for repo in r["nodes"]:
            if not repo["isFork"]:
                for e in repo["languages"]["edges"]:
                    name = e["node"]["name"]
                    langs[name] = langs.get(name, 0) + e["size"]
        if not r["pageInfo"]["hasNextPage"]:
            break
        cursor = r["pageInfo"]["endCursor"]

    created = api("query($login:String!){user(login:$login){createdAt}}", login=login)["createdAt"]
    now = datetime.now(timezone.utc)
    days = {}
    for year in range(int(created[:4]), now.year + 1):
        end = now.strftime("%Y-%m-%dT%H:%M:%SZ") if year == now.year else f"{year}-12-31T23:59:59Z"
        cal = api("""query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){
          contributionsCollection(from:$from,to:$to){contributionCalendar{
            weeks{contributionDays{date contributionCount}}}}}}""",
            login=login, **{"from": f"{year}-01-01T00:00:00Z", "to": end})
        for week in cal["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in week["contributionDays"]:
                days[date.fromisoformat(d["date"])] = d["contributionCount"]
    return repos, langs, days


def streaks(days, today):
    best = (0, None, None)
    run, start, prev = 0, None, None
    for d in sorted(k for k in days if k <= today):
        if days[d]:
            if not run or d - prev != timedelta(days=1):
                run, start = 0, d
            run, prev = run + 1, d
            if run > best[0]:
                best = (run, start, d)
        elif d != today:  # an empty today does not break the streak yet
            run = 0
    current = (run, start, prev) if run else (0, None, None)
    return current, best


def span(a, b):
    if not a:
        return "No active streak"
    f = lambda d: f"{d:%b} {d.day}, {d.year}"
    return f(a) if a == b else f"{f(a)} to {f(b)}"


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}" font-family="{FONT}">'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="{BG}" stroke="{LINE}"/>{body}</svg>')


def text(x, y, s, size, fill=TEXT, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(str(s))}</text>')


def repo_badge(n):
    body = text(20, 27, "Public repositories", 15, MUTED) + text(220, 28, n, 18, CYAN, 700, "end")
    return svg(240, 44, f"{n} public repositories", body)


def languages_card(langs):
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:5]
    rest = total - sum(v for _, v in top)
    if rest:
        top.append(("Other", rest))
    body = text(32, 44, "Most used languages", 22, TEXT, 600)
    body += '<clipPath id="bar"><rect x="32" y="66" width="536" height="10" rx="5"/></clipPath><g clip-path="url(#bar)">'
    x = 32.0
    for i, (_, v) in enumerate(top):
        width = 536 * v / total
        body += f'<rect x="{x:.2f}" y="66" width="{width:.2f}" height="10" fill="{SHADES[i]}"/>'
        x += width
    body += "</g>"
    for i, (name, v) in enumerate(top):
        cx, cy = 32 + 284 * (i % 2), 112 + 36 * (i // 2)
        body += f'<circle cx="{cx+5}" cy="{cy-5}" r="5" fill="{SHADES[i]}"/>'
        body += text(cx + 20, cy, name, 17)
        body += text(cx + 252, cy, f"{100*v/total:.1f}%", 17, MUTED, 400, "end")
    height = 136 + 36 * (max(len(top) - 1, 0) // 2)
    label = "Most used languages: " + ", ".join(f"{n} {100*v/total:.1f}%" for n, v in top)
    return svg(600, height, label, body)


def contributions_card(days, today):
    total = sum(v for d, v in days.items() if d <= today)
    active = [d for d, v in days.items() if v and d <= today]
    first = min(active) if active else today
    (cur, ca, cb), (best, ba, bb) = streaks(days, today)
    body = text(32, 44, "Contributions", 22, TEXT, 600)
    # current streak is the focal number; the other two sit below it
    body += text(32, 122, cur, 60, CYAN, 700)
    body += text(568, 100, "Current streak in days", 17, TEXT, 600, "end")
    body += text(568, 124, span(ca, cb), 15, MUTED, 400, "end")
    body += f'<path d="M32 148H568M300 168V246" stroke="{LINE}"/>'
    for x, num, name, note in [
        (32, f"{total:,}", "Total contributions", f"Since {first:%b} {first.year}"),
        (326, best, "Longest streak in days", span(ba, bb)),
    ]:
        body += text(x, 196, num, 34, TEXT, 700) + text(x, 222, name, 16) + text(x, 244, note, 14, MUTED)
    label = f"{total} total contributions, current streak {cur} days, longest streak {best} days"
    return svg(600, 268, label, body)


def build(repos, langs, days, today, out="profile"):
    os.makedirs(out, exist_ok=True)
    for name, data in {"repos": repo_badge(repos), "languages": languages_card(langs),
                       "contributions": contributions_card(days, today)}.items():
        with open(f"{out}/{name}.svg", "w", encoding="utf-8") as f:
            f.write(data)


if __name__ == "__main__":
    build(*fetch(os.environ["LOGIN"]), datetime.now(timezone.utc).date())
