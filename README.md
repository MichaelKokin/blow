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

From this checkout, copy the folder `skills/blow` into `~/.codex/skills/` or `~/.claude/skills/`. If you already have a copy, compare it first. Open a new session in the checkout and ask your agent to run the [fictional search](examples/first-search.md).

> Use the blow skill with examples/first-search.md. I have time for one application. Which one would you choose? Show me the complete draft and what you still need from me.

Look for three things. The agent should recommend the editorial opening, spot a closed listing despite its Apply button and keep a drafted message separate from an actual application.

To try the salary decision above, use this second prompt.

> Use the blow skill to answer the brief in examples/company-check.md. Stay offline and cite the evidence by letter.

## Use your own material

Start with a CV, a transcript or a few notes. Keep a private master CV with the facts behind your work. When a role comes up, select the strongest evidence and check what the employer actually requires.

For a company you’re considering, try asking this before you write a cover letter.

> Who would I report to? Look for a published salary range, including other listings for this same opening. What do people in this office say about deadlines? Show me the sources, what’s uncertain and the one question worth asking at the interview.

**Included in the free skill.** With web access, your agent can check employer pages, public salary ranges, available Glassdoor and Indeed reviews, Levels.fyi, team pages and business news. It can compare those findings with your priorities, flag weak evidence and suggest a next step. For introductions, it can use the contacts and conversations you choose to share. It tracks invitations, messages and applications separately.

**Optional connections.** If your agent supports Model Context Protocol (MCP), it can use a service you’ve connected to fill a specific gap, such as a reporting line in The Org or a professional contact in Ploid. Availability, permissions and costs depend on the provider. You can use the skill without a BLOW account, a BLOW subscription or a paid data service. Your AI provider may charge for usage and process what you share. Keep real applications outside this checkout.

## The BLOW app

I’m also building an app around the skill. The private pilot runs on Mac with a web companion for iPhone. The plan is a free, open-source app for Mac, iPhone and other platforms that works with your own agents. An optional subscription would run agents in the cloud, monitor openings and replies in the background, and cover paid lookups when public sources fall short. This repository contains the standalone skill and examples. The subscription hasn’t launched.

[Agent instructions](skills/blow/SKILL.md) · [MIT license](LICENSE)
