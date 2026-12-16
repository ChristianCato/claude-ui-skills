"""Design history across every project, so builds can't quietly converge on one look.

  python history.py check --shape split-sticky --hero media-switch --ground night-road --type grotesk-swiss ...
  python history.py add   --project "Roam walking holidays" --shape ... (same axes)
  python history.py list  [-n 10]

check exits 1 if a direction shares more than --max (default 2) axes with any of the last --last (default 5) builds.
Use the library ids from layouts.md, catalogue.md, type.md and grounds.md so values compare.
"""
import argparse, datetime, json, pathlib, sys

# ponytail: one JSONL file in the user's home, exact id matching; fuzzy matching only if ids prove too coarse
FILE = pathlib.Path.home() / ".claude" / "web-design-history.jsonl"
AXES = ["shape", "hero", "ground", "type", "accent", "signature", "motion", "nav", "footer"]


def load():
    if not FILE.exists():
        return []
    return [json.loads(l) for l in FILE.read_text(encoding="utf-8").splitlines() if l.strip()]


def norm(v):
    return v.strip().lower() if v else None


def overlaps(entry, axes):
    return [a for a in AXES if axes.get(a) and norm(entry.get(a)) == axes[a]]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["check", "add", "list"])
    p.add_argument("--project")
    p.add_argument("-n", type=int, default=10)
    p.add_argument("--last", type=int, default=5)
    p.add_argument("--max", type=int, default=2)
    for a in AXES:
        p.add_argument("--" + a)
    args = p.parse_args(argv)
    axes = {a: norm(getattr(args, a)) for a in AXES if getattr(args, a)}
    past = load()

    if args.cmd == "list":
        for e in past[-args.n:]:
            print(e["date"], e.get("project", ""), " | ".join(f"{a}={e[a]}" for a in AXES if e.get(a)))
        return 0

    if args.cmd == "add":
        if not args.project:
            p.error("add needs --project")
        FILE.parent.mkdir(parents=True, exist_ok=True)
        entry = {"date": datetime.date.today().isoformat(), "project": args.project, **axes}
        with FILE.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
        print("saved:", entry)
        return 0

    # check
    clash = False
    for e in past[-args.last:]:
        same = overlaps(e, axes)
        if same:
            flag = len(same) > args.max
            clash |= flag
            print(("TOO CLOSE " if flag else "shares    ") + f"{e.get('project', '?')} ({e['date']}): " + ", ".join(f"{a}={e[a]}" for a in same))
    if not past:
        print("No history yet: nothing to repeat.")
    elif not clash:
        print(f"OK: no build in the last {args.last} shares more than {args.max} axes.")
    # Also flag any single id used in 3+ of the last 10 builds: a library entry turning into a habit
    recent = past[-10:]
    for a, v in axes.items():
        n = sum(1 for e in recent if norm(e.get(a)) == v)
        if n >= 3:
            print(f"HABIT     {a}={v} used in {n} of the last {len(recent)} builds")
            clash = True
    return 1 if clash else 0


if __name__ == "__main__":
    sys.exit(main())
