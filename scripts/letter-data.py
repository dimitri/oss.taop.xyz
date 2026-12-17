#!/usr/bin/env python3
"""Build data/letters/<slug>.json for a quarterly letter from the GitHub history.

    scripts/letter-data.py 2026-q4 2026-10-01 2026-12-31

Needs the `gh` CLI, authenticated. Every issue and pull request closed in the
period, per project, with its link, its author, and which pull request fixed
which issue. Authors other than the maintainers are flagged as contributors,
so the letter can thank them. The ledger shortcode renders the file.
"""
import json, subprocess, sys, pathlib

PROJECTS = [
    ("pgloader", "dimitri/pgloader"),
    ("pgcopydb", "dimitri/pgcopydb"),
    ("pg_auto_failover", "hapostgres/pg_auto_failover"),
    ("pgextwlist", "dimitri/pgextwlist"),
]
MAINTAINERS = {"dimitri"}


def gh(*args):
    out = subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def opened(kind, repo, start, end):
    """Items opened in the period, with where they stand today."""
    cmd = "pr" if kind == "pr" else "issue"
    items = gh(cmd, "list", "-R", repo, "--state", "all", "--search", f"created:{start}..{end}",
               "-L", "500", "--json", "number,title,author,url,state")
    return [{"n": i["number"], "title": i["title"], "url": i["url"], "by": i["author"]["login"],
             "state": i["state"].lower()} for i in sorted(items, key=lambda i: i["number"])]


def main(slug, start, end):
    projects, contributors = [], set()
    for name, repo in PROJECTS:
        prs = gh("pr", "list", "-R", repo, "--state", "all", "--search", f"closed:{start}..{end}",
                 "-L", "500", "--json", "number,title,author,mergedAt,url,closingIssuesReferences")
        issues = gh("issue", "list", "-R", repo, "--state", "all", "--search", f"closed:{start}..{end}",
                    "-L", "500", "--json", "number,title,author,url,stateReason,closedByPullRequestsReferences")
        merged, closed = [], []
        for p in sorted(prs, key=lambda p: p["number"]):
            row = {"n": p["number"], "title": p["title"], "url": p["url"], "by": p["author"]["login"]}
            (merged if p["mergedAt"] else closed).append(row)
            if p["mergedAt"] and row["by"] not in MAINTAINERS:
                contributors.add(row["by"])
        resolved = []
        for i in sorted(issues, key=lambda i: i["number"]):
            by = [{"n": r["number"], "url": r["url"]} for r in i.get("closedByPullRequestsReferences") or []]
            resolved.append({"n": i["number"], "title": i["title"], "url": i["url"],
                             "by": i["author"]["login"], "fixedBy": by,
                             "reason": i.get("stateReason") or ""})
        rel = gh("api", f"repos/{repo}/releases")
        releases = [{"tag": r["tag_name"], "url": r["html_url"], "date": r["published_at"][:10]}
                    for r in rel if start <= r["published_at"][:10] <= end]
        latest = ({"tag": rel[0]["tag_name"], "url": rel[0]["html_url"], "date": rel[0]["published_at"][:10]}
                  if rel else None)
        projects.append({"name": name, "repo": repo, "merged": merged, "closed": closed,
                         "issues": resolved, "releases": releases,
                         "lastRelease": latest,
                         "opened": {"prs": opened("pr", repo, start, end),
                                    "issues": opened("issue", repo, start, end)}})
    data = {"from": start, "to": end, "maintainers": sorted(MAINTAINERS),
            "contributors": sorted(contributors, key=str.lower), "projects": projects}
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "letters" / f"{slug}.json"
    out.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(out, sum(len(p["merged"]) for p in projects), "merged,",
          sum(len(p["issues"]) for p in projects), "issues")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
