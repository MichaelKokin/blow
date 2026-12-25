# Suggest an improvement

BLOW is a small project. The most useful thing you can send is one real situation where it got in your way. English and Russian are both fine.

- **[Suggest an improvement](https://github.com/MichaelKokin/blow/issues/new?template=feature.yml)** if BLOW should do something it doesn’t do yet.
- **[Report a bug](https://github.com/MichaelKokin/blow/issues/new?template=bug.yml)** if it did the wrong thing and you can describe how to repeat it.

## Keep personal data out

Issues are public. Please don’t post real CVs, profiles, messages, recruiter names, private job links or screenshots of your tracker. Make up a candidate and a company instead. The [first search example](examples/first-search.md) shows what that can look like.

If you posted something private by mistake, delete the issue text and its edit history, then replace it with a made-up version.

## What happens next

Claude helps review each suggestion: what problem it solves, how important it is and how much work it would take. Michael decides what gets built. There’s no promised reply time.

## Changing the code

Open an issue first, so nobody spends an evening on something that won’t fit. Keep a pull request to one change and use made-up data in examples. Before you send it, run this from the root of the repository with Python 3.10 or later.

```sh
python3 -m unittest discover -s tests
```

If you change [the skill](skills/blow/SKILL.md), include the prompt you tried and what the agent answered before and after. Contributions are covered by the [MIT license](LICENSE).
