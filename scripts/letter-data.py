#!/usr/bin/env python3
"""Build data/letters/<slug>.json for a quarterly letter from the GitHub history.

    scripts/letter-data.py 2026-q4 2026-10-01 2026-12-31

Needs the `gh` CLI, authenticated. Every issue and pull request closed in the
period, per project, with its link, its author, and which pull request fixed
which issue. Authors other than the maintainers are flagged as contributors,
so the letter can thank them. The ledger shortcode renders the file.
"""
import datetime, json, subprocess, sys, pathlib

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


def backlog(repo, start, end):
    """Open issues and pull requests, and how many are still waiting for a
    first maintainer reply, at the start of the period and at its end (or
    today, if the period is not over). Outside contributors only count as
    waiting; a maintainer's own items never do."""
    asof = min(end, datetime.date.today().isoformat())
    items = {
        "issues": gh("issue", "list", "-R", repo, "--state", "all", "-L", "3000",
                     "--json", "number,author,createdAt,closedAt,comments"),
        "prs": gh("pr", "list", "-R", repo, "--state", "all", "-L", "3000",
                  "--json", "number,author,createdAt,closedAt,comments,reviews"),
    }

    def at(t):
        out = {"issues": 0, "prs": 0, "waitingIssues": 0, "waitingPRs": 0}
        for kind, rows in items.items():
            for r in rows:
                if r["createdAt"] >= t or (r["closedAt"] and r["closedAt"] < t):
                    continue
                out[kind] += 1
                if r["author"]["login"] in MAINTAINERS:
                    continue
                replies = [c["author"]["login"] for c in r["comments"]
                           if c["createdAt"] < t and c["author"]["login"] in MAINTAINERS]
                replies += [v["author"]["login"] for v in r.get("reviews") or []
                            if (v.get("submittedAt") or "") < t and v["author"]["login"] in MAINTAINERS]
                if not replies:
                    out["waiting" + ("Issues" if kind == "issues" else "PRs")] += 1
        return out

    return {"asOf": asof, "start": at(start + "T00:00:00Z"), "end": at(asof + "T23:59:59Z")}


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
                         "backlog": backlog(repo, start, end),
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
