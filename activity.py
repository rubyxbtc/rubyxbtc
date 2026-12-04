"""Draw a dated profile card from public GitHub data."""

import json
from collections import Counter
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

user = "rubyxbtc"
api = "https://api.github.com/users/" + user


def read(url):
    with urlopen(
        Request(url, headers={"User-Agent": "rubyxbtc-profile"}), timeout=30
    ) as response:
        return response.read().decode()


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "data-date" in a and "data-level" in a:
            self.days[date.fromisoformat(a["data-date"])] = int(a["data-level"])


def draw(days, repos, languages):
    if len(days) < 350:
        raise ValueError("Incomplete contribution calendar")
    end = max(days)
    start = min(days)
    origin = start - timedelta(days=(start.weekday() + 1) % 7)
    streak = 0
    cursor = end if days[end] else end - timedelta(days=1)
    while days.get(cursor):
        streak += 1
        cursor -= timedelta(days=1)
    colors = ["#392c40", "#65445f", "#995b80", "#dd87a9", "#ffc1d2"]
    cells = []
    for day, level in sorted(days.items()):
        week, row = divmod((day - origin).days, 7)
        cells.append(
            f'<rect x="{26 + week * 15}" y="{78 + row * 15}" width="12" height="12" rx="3" fill="{colors[level]}"><title>{day}, activity level {level}</title></rect>'
        )
    langs = escape(
        " / ".join(k for k, v in languages.most_common(3)) or "No language data"
    )
    active = sum(bool(v) for v in days.values())
    stars = sum(r["stargazers_count"] for r in repos)
    forks = sum(r["forks_count"] for r in repos)
    # The small trail moves along the margin so it never obscures a day.
    trail = "".join(
        f'<circle cx="{-i * 7}" cy="0" r="{5 - i * 0.55}" fill="#ffc0ce" opacity="{1 - i * 0.11}"/>'
        for i in range(7)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="850" height="274" viewBox="0 0 850 274">
<title>Public GitHub activity through {end}</title>
<style>text{{font:16px system-ui,sans-serif;fill:#fff2ed}}.muted{{fill:#d7bdd6;font-size:14px}}@media(prefers-reduced-motion:reduce){{.trail{{display:none}}}}</style>
<rect width="850" height="274" rx="14" fill="#211b29"/>
<text x="26" y="35">{active} active days   ·   Current streak {streak} {"day" if streak == 1 else "days"}</text>
<text class="muted" x="820" y="35" text-anchor="end">{start} to {end}</text>
<g class="trail" transform="translate(70 58)"><g>{trail}<animateTransform attributeName="transform" type="translate" values="0 0;740 0;0 0" dur="24s" repeatCount="indefinite"/></g></g>
{chr(10).join(cells)}
<text x="26" y="216">{len(repos)} original public repositories   ·   {stars} stars   ·   {forks} forks</text>
<text class="muted" x="26" y="246">Top languages by code size, excluding forks   ·   {langs}</text>
</svg>\n"""


def main():
    calendar = Calendar()
    calendar.feed(read(f"https://github.com/users/{user}/contributions"))
    repos = []
    page = 1
    while True:
        batch = json.loads(read(f"{api}/repos?type=owner&per_page=100&page={page}"))
        repos.extend(r for r in batch if not r["fork"])
        if len(batch) < 100:
            break
        page += 1
    languages = Counter()
    for repo in repos:
        languages.update(json.loads(read(repo["languages_url"])))
    Path(__file__).with_name("activity.svg").write_text(
        draw(calendar.days, repos, languages), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
