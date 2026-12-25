# BLOW
**Jobs worth doing.**

![A balloon dog at a job interview](media/hire-blow.jpg)

BLOW is a free, open-source job search skill for Codex and Claude Code. Bring one vacancy and a story about your work. Check who runs the team, what the employer has disclosed about pay and who might introduce you. If you decide to apply, BLOW helps you choose a project, tailor your CV and draft a message for review.

## Would you take the interview?

You want at least **€60,000 in base pay**. The job board shows **€65,000–€78,000**. The company’s careers page says nothing about pay. You only have time for one more interview this month.

**[Check the evidence →](examples/company-check.md)**

<details>
<summary>See what changes the decision</summary>

**Wait for the recruiter’s answer.** The board estimated the pay. The employer published a €54,000–€59,000 base range for the same Barcelona opening in its hiring bulletin. Even the top of the band falls €1,000 short. The bonus is discretionary.

You already asked the recruiter about flexibility by InMail. The separate connection request is still pending. Leave both alone for now.

</details>

You can also [try three decisions about conflicting job listings](examples/closed-or-open.md). Both exercises use fictional records and work offline.

## Try it in five minutes

**Install it.** Send this to Claude Code or Codex and let it write the files. If you already have a copy, ask the agent to compare it first.

> Install the BLOW skill from https://github.com/MichaelKokin/blow: copy its skills/blow folder into my skills folder (~/.claude/skills/ for Claude Code, ~/.codex/skills/ for Codex).

<details>
<summary>Install from the terminal</summary>

For Codex, replace `~/.claude` with `~/.codex`.

```sh
git clone https://github.com/MichaelKokin/blow.git
mkdir -p ~/.claude/skills
cp -R blow/skills/blow ~/.claude/skills/
```

</details>

**Run the demo.** Open a new session and try the [fictional search](examples/first-search.md). You don’t need your own data yet.

> Use the blow skill with the made-up example at https://raw.githubusercontent.com/MichaelKokin/blow/main/examples/first-search.md. I have time for one application. Which one would you choose? Show me the complete draft and what you still need from me.

Look for three things. The agent should recommend the editorial opening, spot a closed listing despite its Apply button and keep a drafted message separate from an actual application.

To try the salary decision above, open a session in a checkout of this repository and use this prompt.

> Use the blow skill to answer the brief in examples/company-check.md. Stay offline and cite the evidence by letter.

## Use your own material

Create an empty folder outside this checkout, start your agent in it and send this.

> Use the blow skill. This folder is my private job search. Create master-cv.md with my experience and tracker.md for jobs, people, dates and next steps. Ask me one question at a time.

The next day, open the same folder and ask, “Use the blow skill. What should I do today?”

Start with a CV, a transcript or a few notes. Keep a private master CV with the facts behind your work. When a role comes up, select the strongest evidence and check what the employer actually requires.

For a company you’re considering, try asking this before you write a cover letter.

> Who would I report to? Look for a published salary range, including other listings for this same opening. What do people in this office say about deadlines? Show me the sources, what’s uncertain and the one question worth asking at the interview.

**Included in the free skill.** With web access, your agent can check employer pages, public salary ranges, available Glassdoor and Indeed reviews, Levels.fyi, team pages and business news. It can compare those findings with your priorities, flag weak evidence and suggest a next step. For introductions, it can use the contacts and conversations you choose to share. It tracks invitations, messages and applications separately.

**Optional connections.** If your agent supports Model Context Protocol (MCP), it can use a service you’ve connected to fill a specific gap, such as a reporting line in The Org or a professional contact in Ploid. Availability, permissions and costs depend on the provider. You can use the skill without a BLOW account, a BLOW subscription or a paid data service. Your AI provider may charge for usage and process what you share. Keep real applications outside this checkout.

## The BLOW app

I’m also building an app around the skill. The private pilot runs on Mac with a web companion for iPhone. The plan is a free, open-source app for Mac, iPhone and other platforms that works with your own agents. An optional subscription would run agents in the cloud, monitor openings and replies in the background, and cover paid lookups when public sources fall short. This repository contains the standalone skill and examples. The subscription hasn’t launched.

## Suggest an improvement

Tell me about [a situation where BLOW could help more](https://github.com/MichaelKokin/blow/issues/new?template=feature.yml) or [a bug you can repeat](https://github.com/MichaelKokin/blow/issues/new?template=bug.yml). Issues are public, so use made-up people and companies. [How suggestions are reviewed](CONTRIBUTING.md).

[Agent instructions](skills/blow/SKILL.md) · [MIT license](LICENSE)
