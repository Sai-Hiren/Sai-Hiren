#!/usr/bin/env python3
"""Pull the live numbers from GitHub and rewrite stats.json + body-04.svg.

Run daily (cron / Task Scheduler / a GitHub Action). Needs a token only to read
the contribution calendar; the public stats need none.

    GH_TOKEN=... python3 build/refresh_stats.py
"""
import json, os, subprocess, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "stats.json")
USER = "Sai-Hiren"

Q = """
{ user(login:"%s") {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions totalPullRequestContributions
      contributionCalendar { totalContributions
        weeks { contributionDays { date contributionCount } } }
    }
    repositories(first:100, privacy:PUBLIC) {
      totalCount
      nodes { stargazerCount defaultBranchRef { target { ... on Commit {
        history { totalCount } } } } }
    }
  } }
""" % USER


def gh(args, data=None):
    p = subprocess.run(["gh"] + args, input=data, capture_output=True, text=True)
    if p.returncode:
        sys.exit(p.stderr.strip())
    return json.loads(p.stdout) if p.stdout.strip() else {}


def streaks(days):
    cur = best = run = 0
    for n in days:
        run = run + 1 if n > 0 else 0
        best = max(best, run)
    for n in reversed(days):
        if n <= 0:
            break
        cur += 1
    return cur, best


def main():
    d = gh(["api", "graphql", "-f", f"query={Q}"])["data"]["user"]
    cc = d["contributionsCollection"]
    weeks = cc["contributionCalendar"]["weeks"]
    days = [w["contributionDays"] for w in weeks]
    start = days[0][0]["date"]          # the calendar's own first day

    # the calendar is a grid of weeks; flatten column-major, oldest first
    flat = [day["contributionCount"] for wk in days for day in wk]
    commits = sum(r["defaultBranchRef"]["target"]["history"]["totalCount"]
                  for r in d["repositories"]["nodes"]
                  if r["defaultBranchRef"])
    cur, best = streaks([day["contributionCount"] for wk in days for day in wk])

    stats = {
        "total_contributions": cc["contributionCalendar"]["totalContributions"],
        "total_commits": commits,
        "public_repos": d["repositories"]["totalCount"],
        "followers": d["followers"]["totalCount"],
        "stars": sum(r["stargazerCount"] for r in d["repositories"]["nodes"]),
        "current_streak": cur,
        "longest_streak": best,
        "active_days": sum(1 for n in flat if n > 0),
        "total_prs": cc["totalPullRequestContributions"],
        "verified": datetime.date.today().isoformat(),
        "start": start,
        "days": flat,
    }
    json.dump(stats, open(OUT, "w"))
    print(f"contributions={stats['total_contributions']} commits={stats['total_commits']} "
          f"repos={stats['public_repos']} followers={stats['followers']} "
          f"streak={cur} best={best}")

    r = subprocess.run([sys.executable, os.path.join(HERE, "build_kick.py")])
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
