import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def puzzle_date(year=None, day=None):
    """Default to today's puzzle (unlocks at midnight EST), but only in December."""
    if year and day:
        return year, day
    today = datetime.now(timezone(timedelta(hours=-5)))
    if today.month != 12:
        raise ValueError("year and day are required outside December")
    return year or today.year, day or today.day


def request(path, data=None):
    body = urllib.parse.urlencode(data).encode() if data else None
    cookie = f"session={os.environ['AOC_SESSION']}"
    headers = {"Cookie": cookie, "User-Agent": "AdventofCode-runner"}
    req = urllib.request.Request(f"https://adventofcode.com/{path}", body, headers)
    with urllib.request.urlopen(req) as r:
        return r.read().decode()


def submit(part, answer, year=None, day=None):
    """Submit an answer, sleeping through any rate limit, and return the reply."""
    year, day = puzzle_date(year, day)
    while True:
        html = request(f"{year}/day/{day}/answer", {"level": part, "answer": answer})
        article = re.findall(r"<article>(.*?)</article>", html, re.DOTALL)[0]
        msg = re.sub(r"<.*?>", "", article).strip()
        wait = re.search(r"You have (?:(\d+)m )?(\d+)s left to wait", msg)
        if not wait:
            return msg
        print(wait[0])
        time.sleep(int(wait[1] or 0) * 60 + int(wait[2]))


def skip_reason(part, answer, rejected):
    if answer in ("0", "None") or " " in answer:
        return "doesn't look like an answer"
    for p, prev, hint in rejected:
        if p == part and answer == prev:
            return "already rejected"
        bounded = p == part and hint and answer.lstrip("-").isdigit()
        if bounded and (int(answer) > int(prev)) == (hint == "high"):
            return f"{prev} was already too {hint}"


def run(year, day, dry_run=False):
    script = ROOT / f"src/{year}/day{day:02}.py"
    out = subprocess.check_output([sys.executable, script], text=True)
    print(out, end="")
    answers = out.strip().splitlines()
    assert len(answers) <= 2, "expected one answer per line"

    page = request(f"{year}/day/{day}")
    accepted = re.findall(r"answer was <code>(.*?)</code>", page)
    log = ROOT / f"data/{year}/day{day:02}.rejected.json"
    rejected = json.loads(log.read_text()) if log.exists() else []

    for part, answer in enumerate(answers, 1):
        if part <= len(accepted):
            right = accepted[part - 1]
            print(f"part {part}: {answer}", "✓" if answer == right else f"✗ ({right})")
            continue
        if reason := skip_reason(part, answer, rejected) or dry_run and "dry run":
            print(f"part {part}: {answer} not submitted: {reason}")
            return
        msg = submit(part, answer, year, day)
        print(f"part {part}: {answer} → {re.split(r'(?<=[.!?]) ', msg)[0]}")
        if msg.startswith("That's not"):
            hint = re.search(r"too (high|low)", msg)
            rejected.append([part, answer, hint and hint[1]])
            log.write_text(json.dumps(rejected))
        if not msg.startswith("That's the right"):
            return


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("year", type=int, nargs="?")
    p.add_argument("day", type=int, nargs="?")
    p.add_argument("-d", "--dry-run", action="store_true")
    args = p.parse_args()
    run(*puzzle_date(args.year, args.day), args.dry_run)


if __name__ == "__main__":
    main()
