"""Read recent BLOW Desktop conversations for the candidate on this Mac."""
import argparse
import json
import sqlite3
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", help="Exact conversation scope from the list, such as home or a vacancy ID")
    args = parser.parse_args()
    database = Path.home() / "Library/Application Support/BLOW Personal/workspace.sqlite"
    if not database.is_file():
        parser.exit(1, "BLOW Desktop workspace unavailable.\n")
    with sqlite3.connect(database.as_uri() + "?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        if not db.execute("SELECT 1 FROM sqlite_master WHERE name='desktop_agent_turns'").fetchone():
            parser.exit(0, "No BLOW Desktop conversations yet.\n")
        if args.scope:
            sql = """SELECT scope, created_at, role, question, state, answer, draft, saved
                     FROM desktop_agent_turns WHERE scope=? ORDER BY rowid DESC LIMIT 20"""
            if db.execute("SELECT 1 FROM sqlite_master WHERE name='desktop_agent_contacts'").fetchone():
                sql = """SELECT t.scope, t.created_at, t.role, t.question, t.state, t.answer, t.draft, t.saved,
                                json_extract(c.proposal, '$.record.name') AS proposed_contact,
                                c.saved_id AS saved_contact_id
                         FROM desktop_agent_turns t LEFT JOIN desktop_agent_contacts c ON c.turn_id=t.id
                         WHERE t.scope=? ORDER BY t.rowid DESC LIMIT 20"""
            rows = reversed(db.execute(sql, (args.scope,)).fetchall())
        else:
            sql = """SELECT scope, role, MAX(created_at) AS latest, COUNT(*) AS turns
                     FROM desktop_agent_turns GROUP BY scope ORDER BY latest DESC LIMIT 25"""
            rows = db.execute(sql)
        print(json.dumps([dict(row) for row in rows], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
