# Would you still apply?

Three jobs at a fictional studio. Decide which one deserves your next hour, then open the answers. These are frozen examples, so nothing here needs a login.

### 01　Editorial Producer　·　Barcelona
The job board archived SK-41 yesterday. The studio still accepts applications for SK-41 in Barcelona. You have a draft.

<details><summary>What would BLOW do?</summary>

**Bring it back.** The company, location and reference match. Review the draft and use the studio’s form. A saved draft still needs your approval.
</details>

### 02　Brand Director　·　Barcelona
The job board says SK-16 is open. The studio says “Position filled” above a big Apply button. You applied last week.

<details><summary>What would BLOW do?</summary>

**Archive the listing.** Keep the application, the version of your CV you sent and the conversation. The posting closing tells you nothing about your individual result.
</details>

### 03　Creative Producer　·　London
The employer’s link for SK-87 returns a 404. You find a Creative Producer role in New York.

<details><summary>What would BLOW do?</summary>

**Keep London unverified.** Check the studio’s current openings for the same location and reference. Save the New York opening separately if you want to consider it.
</details>

## Try to break it

Run from the root of the repository with Python 3.10 or later.

```sh
python3 skills/blow/scripts/review_posting.py examples/postings.json
python3 -m unittest discover -s tests
```

In a copy of [the snapshots](postings.json), change the employer location for SK-41 to Madrid. Run the first command again. The decision changes to **Check identity**.

This small example isolates one decision from the private app. It reads supplied evidence and never visits a job board.
