#!/usr/bin/env python3
"""Multi-platform GitHub release-asset downloads. Public counters, no telemetry.

Produces a timestamped dashboard and three self-hosted README download badges.
Counts originate from GitHub's official release-asset download_count field.
"""
import html
import json
import math
import os
import re
from datetime import date, datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
HISTORY = ROOT / "assets/download-dashboard-history.json"
SVG = ROOT / "assets/download-dashboard.svg"
LEDGER = ROOT / "assets/download-ledger.json"
REPO = "1n50mn14c933k/MEDIA_KOLFAT"
PLATFORMS = ("windows", "linux", "macos")
README_BADGES = {
    "windows": ROOT / "assets/download-count-windows.svg",
    "linux": ROOT / "assets/download-count-linux.svg",
    "macos": ROOT / "assets/download-count-macos.svg",
}
README_BADGE_COLORS = {
    "windows": ("#152b42", "#168fe5"),
    "linux": ("#3c291d", "#ff913f"),
    "macos": ("#263445", "#8b5cf6"),
}
LABELS = {"windows": "WINDOWS", "linux": "LINUX", "macos": "macOS"}
COLORS = {"windows": "#e8edf1", "linux": "#ff914d", "macos": "#9ca4ad"}
EXCLUDE = re.compile(r"(?:sha[-_]?256|checksum|checksums|signature|\.sig$|\.asc$|\.sha\d+$|sbom)", re.I)
MAC_HINT = re.compile(r"(?:macos|mac[-_ ]?os|darwin|osx|apple[-_ ]?silicon)", re.I)
LINUX_HINT = re.compile(r"(?:linux|ubuntu|debian|fedora|appimage)", re.I)
WINDOWS_HINT = re.compile(r"(?:windows|win[-_ ]?(?:x64|arm64)|setup)", re.I)


def classify(name, tag=""):
    """Only count binary distribution packages; never checksums or source archives."""
    name = str(name)
    lower = name.lower()
    if EXCLUDE.search(name):
        return None
    # Portable native binaries and OS-specific package formats.
    if lower.endswith((".appimage", ".deb", ".rpm", ".pkg.tar.zst", ".flatpak", ".snap")):
        return "linux"
    if lower.endswith((".exe", ".msi", ".msix", ".msixbundle", ".appx", ".appxbundle")):
        return "windows"
    if lower.endswith((".dmg", ".pkg")):
        return "macos"
    # Generic archives are counted only when the asset or its release explicitly
    # identifies a platform. This avoids treating source-code archives as installers.
    if lower.endswith((".tar.gz", ".tgz", ".zip", ".7z")):
        identifying = name + " " + str(tag)
        found = [p for p, rx in (("macos", MAC_HINT), ("linux", LINUX_HINT),
                                  ("windows", WINDOWS_HINT)) if rx.search(identifying)]
        return found[0] if len(found) == 1 else None
    return None


def collect(releases):
    totals = {p: 0 for p in PLATFORMS}
    assets = []
    for release in releases:
        if release.get("draft"):
            continue
        for asset in release.get("assets", []):
            name = asset.get("name", "")
            platform = classify(name, release.get("tag_name", ""))
            if platform is None:
                continue
            count = asset.get("download_count")
            if isinstance(count, bool) or not isinstance(count, int) or count < 0:
                raise ValueError("Invalid GitHub asset download count: " + str(name))
            identifier = asset.get("id")
            if isinstance(identifier, bool) or not isinstance(identifier, int):
                raise ValueError("Missing numeric GitHub asset ID: " + str(name))
            totals[platform] += count
            assets.append({"id": identifier, "name": str(name), "os": platform,
                           "version": release.get("tag_name", ""), "count": count})
    assets.sort(key=lambda a: (-a["count"], a["os"], a["name"]))
    active = {p: any(a["os"] == p for a in assets) for p in PLATFORMS}
    return {"totals": totals, "assets": assets, "active": active}



def build_ledger(previous, live, now, history=None):
    """Keep the last verified count of every GitHub asset ID, across all OS versions.

    A retired asset is preserved at the last count actually observed before
    deletion. Missing observations cannot be guessed or reconstructed.
    """
    timestamp = now.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    if previous and (previous.get("schema_version") != 1 or
                     previous.get("repository") != REPO or
                     not isinstance(previous.get("assets"), list)):
        raise ValueError("Invalid download ledger; refusing to replace historical counters")
    by_id = {}
    for item in previous.get("assets", []):
        ident = item.get("id")
        if type(ident) is not int or ident in by_id:
            raise ValueError("Duplicate or invalid archived asset ID")
        if item.get("os") not in PLATFORMS or not isinstance(item.get("version"), str) or not isinstance(item.get("name"), str):
            raise ValueError("Invalid archived release metadata")
        count = item.get("download_count")
        if type(count) is not int or count < 0:
            raise ValueError("Invalid archived download count")
        by_id[ident] = dict(item)
    present_ids = set()
    for asset in live["assets"]:
        ident = asset["id"]
        if ident in present_ids:
            raise ValueError("Duplicate live asset ID")
        present_ids.add(ident)
        old = by_id.get(ident)
        if old is not None:
            if (old["name"], old["os"], old["version"]) != (asset["name"], asset["os"], asset["version"]):
                raise ValueError("GitHub asset identity changed: " + str(ident))
            if asset["count"] < old["download_count"]:
                raise ValueError("GitHub asset count unexpectedly decreased: " + str(ident))
            old["download_count"] = asset["count"]
            old["last_seen_at_utc"] = timestamp
            old["state"] = "published"
        else:
            by_id[ident] = {
                "id": ident, "name": asset["name"], "os": asset["os"],
                "version": asset["version"], "download_count": asset["count"],
                "first_seen_at_utc": timestamp, "last_seen_at_utc": timestamp,
                "state": "published"
            }
    for ident, asset in by_id.items():
        if ident not in present_ids:
            asset["state"] = "retired"
    totals = {p: sum(a["download_count"] for a in by_id.values() if a["os"] == p)
              for p in PLATFORMS}
    if history:
        for p in PLATFORMS:
            old_peak = max((row["counts"].get(p) or 0) for row in history)
            if totals[p] < old_peak:
                raise ValueError("Ledger would erase prior observed " + p +
                                 " downloads; restore the missing asset counts before publishing")
    return {"schema_version": 1, "repository": REPO, "updated_at_utc": timestamp,
            "totals": totals, "assets": sorted(by_id.values(), key=lambda a: a["id"])}


def lifetime_observation(live, ledger):
    """Historical totals include retired assets; current asset list remains live."""
    return {"totals": dict(ledger["totals"]), "assets": live["assets"],
            "active": {p: any(a["os"] == p for a in ledger["assets"]) for p in PLATFORMS}}

def github_releases():
    if os.environ.get("GITHUB_REPOSITORY", REPO).lower() != REPO.lower():
        raise RuntimeError("Unexpected GitHub repository")
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN", "")
    headers = {"User-Agent": "MEDIA-KOLFAT-download-dashboard",
               "Accept": "application/vnd.github+json",
               "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = "Bearer " + token
    all_releases = []
    for page in range(1, 21):
        url = f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}"
        with urlopen(Request(url, headers=headers), timeout=30) as response:
            releases = json.load(response)
        if not isinstance(releases, list):
            raise ValueError("Unexpected GitHub Releases API response")
        all_releases.extend(releases)
        if len(releases) < 100:
            return all_releases
    raise RuntimeError("Release pagination limit reached; refusing partial totals")


def read_history(raw):
    if not raw:
        return []
    version = raw.get("schema_version")
    if version == 1:
        # Historical Windows-only observations are preserved exactly.
        # Other platforms were NOT measured; null is not zero.
        return [{"date": s["date"], "counts": {
            "windows": s["github_exe_downloads"], "linux": None, "macos": None}}
                for s in raw["snapshots"]]
    if version == 2:
        rows = []
        for s in raw["snapshots"]:
            date.fromisoformat(s["date"])
            counts = {p: s["counts"].get(p) for p in PLATFORMS}
            if any(v is not None and
                   (isinstance(v, bool) or not isinstance(v, int) or v < 0)
                   for v in counts.values()):
                raise ValueError("Invalid historical download count")
            rows.append({"date": s["date"], "counts": counts})
        return rows
    raise ValueError("Unknown dashboard history schema; refusing to discard history")


def update_history(history, observation, today):
    rows = [r for r in history if r["date"] != today.isoformat()]
    rows.append({"date": today.isoformat(), "counts": {
        p: observation["totals"][p] if observation["active"][p] else None
        for p in PLATFORMS}})
    rows.sort(key=lambda r: r["date"])
    if len({r["date"] for r in rows}) != len(rows):
        raise ValueError("Duplicate historical dates")
    return rows


def record_hourly(raw, observation, now):
    """Keep seven days of actual UTC observations, never invent hourly history."""
    rows = []
    for sample in raw.get("hourly_snapshots", []):
        timestamp = datetime.fromisoformat(sample["timestamp"].replace("Z", "+00:00"))
        if timestamp.tzinfo is None:
            raise ValueError("Missing timezone in hourly snapshot")
        counts = sample["counts"]
        if any(v is not None and (type(v) is not int or v < 0)
               for v in (counts.get(p) for p in PLATFORMS)):
            raise ValueError("Invalid hourly counts")
        if now - timedelta(days=7) <= timestamp <= now:
            rows.append({"timestamp": timestamp.isoformat(timespec="seconds").replace("+00:00", "Z"),
                         "counts": {p: counts.get(p) for p in PLATFORMS}})
    current = now.isoformat(timespec="seconds").replace("+00:00", "Z")
    rows = [r for r in rows if r["timestamp"] != current]
    rows.append({"timestamp": current, "counts": {
        p: observation["totals"][p] if observation["active"][p] else None
        for p in PLATFORMS}})
    rows.sort(key=lambda r: r["timestamp"])
    return rows[-200:]


def hourly_rate(rows, platform):
    if len(rows) < 2 or rows[-1]["counts"].get(platform) is None:
        return None
    last = rows[-1]
    prev = next((r for r in reversed(rows[:-1])
                 if r["counts"].get(platform) is not None), None)
    if prev is None:
        return None
    t1 = datetime.fromisoformat(prev["timestamp"].replace("Z", "+00:00"))
    t2 = datetime.fromisoformat(last["timestamp"].replace("Z", "+00:00"))
    elapsed = (t2-t1).total_seconds()/3600
    delta = last["counts"][platform]-prev["counts"][platform]
    return delta/elapsed if elapsed >= 0.5 and delta >= 0 else None


def daily_rate(history, platform):
    if len(history) < 2:
        return None
    last = history[-1]
    current = last["counts"].get(platform)
    if current is None:
        return None
    # Find the latest previous measured snapshot, without inventing counts
    # for periods before a platform was tracked.
    previous = next((r for r in reversed(history[:-1])
                     if r["counts"].get(platform) is not None), None)
    if previous is None:
        return None
    elapsed = (date.fromisoformat(last["date"]) -
               date.fromisoformat(previous["date"])).days
    if elapsed <= 0 or current < previous["counts"][platform]:
        return None  # Counter reset or invalid comparison
    return (current - previous["counts"][platform]) / elapsed


def step(peak):
    if peak <= 0:
        return 1
    raw = peak / 4
    scale = 10 ** math.floor(math.log10(raw))
    return next(v * scale for v in (1, 2, 5, 10) if v * scale >= raw)


def draw(history, observation, hourly=None, checked_at=None):
    latest = history[-1]
    if checked_at is None:
        checked_at = datetime.combine(date.fromisoformat(latest["date"]), datetime.min.time(), timezone.utc)
    samples = history[-90:]
    hourly = hourly or []
    totals, assets, active = (observation[k] for k in ("totals", "assets", "active"))
    overall = sum(totals.values())
    box = ['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="890" '
           'viewBox="0 0 1100 890" role="img" aria-labelledby="dashTitle dashDesc">',
           '<title id="dashTitle">MEDIA KOLFAT | GitHub Package Downloads</title>',
           '<desc id="dashDesc">Real GitHub Release asset download totals and observed rates '
           'for Windows, Linux, and future macOS packages.</desc>',
           '<rect x="1" y="1" width="1098" height="888" rx="20" fill="#0c0c0c" '
           'stroke="#444" stroke-width="2"/>',
           '<text x="38" y="49" fill="#f7f7f7" font-family="Arial,sans-serif" '
           'font-size="25" font-weight="700">MEDIA KOLFAT | GitHub Downloads Dashboard</text>',
           '<text x="1060" y="74" fill="#b3b3b3" text-anchor="end" '
           'font-family="Arial,sans-serif" font-size="13">Official GitHub release assets | Hourly checks</text>',
           '<path d="M38 91H1062" stroke="#444"/>',
           '<text x="45" y="123" fill="#c9c9c9" font-family="Arial,sans-serif" '
           'font-size="16">ALL PLATFORMS - TOTAL PACKAGE DOWNLOADS</text>',
           f'<text x="45" y="172" fill="#fff" font-family="Arial,sans-serif" '
           f'font-size="48" font-weight="700">{overall:,}</text>',
           '<text x="285" y="165" fill="#aaa" font-family="Arial,sans-serif" '
           'font-size="14">Each download counts a release asset, not an installation</text>']
    for index, platform in enumerate(PLATFORMS):
        x = 38 + index * 347
        status = active[platform]
        value = f'{totals[platform]:,}' if status else "Not released"
        rate = hourly_rate(hourly, platform) if status else None
        if not status:
            rate_text = "Waiting for first package"
        elif rate is None:
            rate_text = "Hourly rate: awaiting 2 checks"
        else:
            rate_text = f"Hourly rate: +{rate:,.1f} downloads/hour"
        n = sum(a["os"] == platform for a in assets)
        box.extend([
            f'<rect x="{x}" y="195" width="329" height="149" rx="14" fill="#171717" stroke="#555"/>',
            f'<rect x="{x+14}" y="212" width="5" height="22" rx="2" fill="{COLORS[platform]}"/>',
            f'<text x="{x+28}" y="231" fill="#ddd" font-family="Arial,sans-serif" '
            f'font-size="17" font-weight="700">{LABELS[platform]}</text>',
            f'<text x="{x+16}" y="285" fill="#fff" font-family="Arial,sans-serif" '
            f'font-size="{30 if not status else 40}" font-weight="700">{value}</text>',
            f'<text x="{x+16}" y="313" fill="#aeb0b2" font-family="Arial,sans-serif" '
            f'font-size="12">{html.escape(rate_text)}</text>',
            f'<text x="{x+16}" y="332" fill="#aeb0b2" font-family="Arial,sans-serif" '
            f'font-size="11">{"No published package" if not status else str(n) + " downloadable package(s)"}</text>'
        ])
    box.extend([
        '<text x="42" y="386" fill="#eee" font-family="Arial,sans-serif" '
        'font-size="19" font-weight="700">Cumulative downloads by platform</text>',
        '<text x="1052" y="385" fill="#aaa" text-anchor="end" '
        'font-family="Arial,sans-serif" font-size="12">Daily history (90 days) | Hourly checks</text>'])
    x0,x1,y0,y1=95,1040,415,607
    vals = [v for row in samples for v in row["counts"].values() if v is not None]
    tick = step(max(vals) if vals else 0)
    maximum = tick*4
    def xcoord(i):
        return 560 if len(samples)==1 else x0+(x1-x0)*i/(len(samples)-1)
    def ycoord(v):
        return y1-(y1-y0)*v/maximum
    for i in range(5):
        val=i*tick
        yp=ycoord(val)
        box.append(f'<path d="M{x0} {yp:.1f}H{x1}" stroke="#383838" stroke-dasharray="4 6"/>')
        box.append(f'<text x="83" y="{yp+5:.1f}" text-anchor="end" '
                   f'fill="#aaa" font-family="Arial,sans-serif" font-size="13">{val:,.0f}</text>')
    for platform in PLATFORMS:
        segments=[]
        current=[]
        for i,s in enumerate(samples):
            value=s["counts"].get(platform)
            if value is None:
                if current: segments.append(current)
                current=[]
            else:
                current.append((xcoord(i),ycoord(value)))
        if current:segments.append(current)
        for segment in segments:
            if len(segment)>1:
                pts=" ".join(f"{x:.1f},{y:.1f}" for x,y in segment)
                box.append(f'<polyline points="{pts}" fill="none" '
                           f'stroke="{COLORS[platform]}" stroke-width="3" stroke-linejoin="round"/>')
            for x,y in segment:
                box.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" '
                           f'fill="{COLORS[platform]}"/>')
    indices=sorted({0,len(samples)//2,len(samples)-1})
    for i in indices:
        stamp=date.fromisoformat(samples[i]["date"]).strftime("%d %b")
        box.append(f'<text x="{xcoord(i):.1f}" y="627" text-anchor="middle" '
                   f'fill="#aaa" font-family="Arial,sans-serif" font-size="12">{stamp}</text>')
    for i,p in enumerate(PLATFORMS):
        xx=305+i*180
        box.append(f'<rect x="{xx}" y="647" width="16" height="4" fill="{COLORS[p]}"/>')
        box.append(f'<text x="{xx+25}" y="654" fill="#ddd" '
                   f'font-family="Arial,sans-serif" font-size="13">{LABELS[p]}</text>')
    box.append('<path d="M38 674H1062" stroke="#444"/>')
    box.append('<text x="42" y="703" fill="#eee" font-family="Arial,sans-serif" '
               'font-size="19" font-weight="700">Published package downloads</text>')
    if not assets:
        box.append('<text x="50" y="750" fill="#ccc" font-family="Arial,sans-serif" '
                   'font-size="16">No downloadable application packages found yet</text>')
    else:
        for i,a in enumerate(assets[:4]):
            yy=735+i*29
            name=a["name"]
            if len(name)>71:name=name[:68]+"..."
            display=f'{LABELS[a["os"]]}  |  {name}'
            box.append(f'<text x="50" y="{yy}" fill="#ddd" font-family="Arial,sans-serif" '
                       f'font-size="14">{html.escape(display)}</text>')
            box.append(f'<text x="1038" y="{yy}" fill="#fff" text-anchor="end" '
                       f'font-family="Arial,sans-serif" font-size="15" font-weight="700">{a["count"]:,}</text>')
        if len(assets)>4:
            box.append(f'<text x="50" y="853" fill="#aaa" font-family="Arial,sans-serif" '
                       f'font-size="12">+ {len(assets)-4} additional package(s) included in the totals</text>')
    box.append(f'<text x="42" y="864" fill="#999" font-family="Arial,sans-serif" '
               f'font-size="12">Last checked: {checked_at.strftime("%Y-%m-%d %H:%M UTC")}  |  '
               'Excludes checksums, source archives and draft releases  |  No in-app tracking</text>')
    box.append('</svg>')
    return "\n".join(box)+"\n"



def render_download_badge(platform, count, checked_at):
    """Self-hosted SVG badge, independent of external badge/CDN APIs."""
    if count is not None and (type(count) is not int or count < 0):
        raise ValueError("Invalid GitHub download count for " + platform)
    value = "N/A" if count is None else f"{count:,}"
    description = html.escape(
        f"{LABELS[platform]}: {value} lifetime GitHub downloads across all published and retired versions, "
        f"checked {checked_at.strftime('%Y-%m-%d %H:%M UTC')}", quote=True)
    left, right = README_BADGE_COLORS[platform]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="160" height="32" viewBox="0 0 160 32" role="img" aria-label="{description}">
  <title>{description}</title>
  <rect width="160" height="32" rx="3" fill="{left}"/>
  <path d="M100 0h57a3 3 0 0 1 3 3v26a3 3 0 0 1-3 3h-57z" fill="{right}"/>
  <text x="50" y="20" text-anchor="middle" fill="#ffffff" font-family="Arial,Helvetica,sans-serif" font-size="10" font-weight="700" letter-spacing="1">DOWNLOADS</text>
  <text x="130" y="21" text-anchor="middle" fill="#ffffff" font-family="Arial,Helvetica,sans-serif" font-size="16" font-weight="700">{html.escape(value)}</text>
</svg>
"""



def main():
    now = datetime.now(timezone.utc)
    old = json.loads(HISTORY.read_text(encoding="utf-8")) if HISTORY.exists() else {}
    previous_history = read_history(old)
    previous_ledger = json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else {}
    live = collect(github_releases())
    ledger = build_ledger(previous_ledger, live, now, previous_history)
    observation = lifetime_observation(live, ledger)
    history = update_history(previous_history, observation, now.date())
    hourly = record_hourly(old, observation, now)
    svg = draw(history, observation, hourly, now)
    HISTORY.parent.mkdir(parents=True, exist_ok=True)
    # Ledger is validated before any output is written. Never prune retired IDs.
    LEDGER.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")
    HISTORY.write_text(json.dumps({
        "schema_version": 2,
        "last_checked_at_utc": now.isoformat(timespec="seconds").replace("+00:00", "Z"),
        "snapshots": history, "hourly_snapshots": hourly
    }, indent=2) + "\n", encoding="utf-8")
    SVG.write_text(svg, encoding="utf-8")
    for platform in PLATFORMS:
        README_BADGES[platform].write_text(
            render_download_badge(platform, observation["totals"][platform], now),
            encoding="utf-8")
    print("All-version lifetime GitHub downloads:", observation["totals"],
          "current assets:", len(live["assets"]),
          "retired assets:", sum(a["state"] == "retired" for a in ledger["assets"]),
          "historical snapshots:", len(history))


if __name__ == "__main__":
    main()
