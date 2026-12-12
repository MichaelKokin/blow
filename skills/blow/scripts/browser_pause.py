"""Remember unfinished LinkedIn checks across BLOW skill runs."""
import argparse
import json
import re
import sqlite3
import uuid

from language import config_path


def scope_id(value):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value):
        raise argparse.ArgumentTypeError("Use a CRM, job or collection ID.")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    pause = commands.add_parser("pause")
    pause.add_argument("scope", type=scope_id)
    pause.add_argument("step", choices=["check-posting", "check-contact", "review-saved"])
    commands.add_parser("pending")
    commands.add_parser("finish").add_argument("ticket", type=uuid.UUID)
    args = parser.parse_args()
    path = config_path().with_name("browser-checks.sqlite")
    if not path.exists() and args.action != "pause":
        print("[]" if args.action == "pending" else '{"removed": false}')
        return
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    path.touch(mode=0o600, exist_ok=True)
    with sqlite3.connect(path, timeout=10) as db:
        db.row_factory = sqlite3.Row
        db.execute("""CREATE TABLE IF NOT EXISTS pending (
            scope TEXT NOT NULL, step TEXT NOT NULL, ticket TEXT NOT NULL UNIQUE,
            PRIMARY KEY(scope, step))""")
        if args.action == "pending":
            result = [dict(row) for row in db.execute("SELECT * FROM pending ORDER BY rowid")]
        elif args.action == "pause":
            inserted = db.execute("INSERT INTO pending VALUES (?, ?, ?) "
                                  "ON CONFLICT(scope, step) DO NOTHING",
                                  (args.scope, args.step, str(uuid.uuid4())))
            row = db.execute("SELECT * FROM pending WHERE scope=? AND step=?",
                             (args.scope, args.step)).fetchone()
            result = {**dict(row), "new": bool(inserted.rowcount)}
        else:
            removed = db.execute("DELETE FROM pending WHERE ticket=?", (str(args.ticket),))
            result = {"removed": bool(removed.rowcount)}
    print(json.dumps(result))


if __name__ == "__main__":
    main()
