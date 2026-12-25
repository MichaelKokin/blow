---
name: blow
description: Help job seekers verify openings, research employers and pay, find introductions, build a master CV, tailor applications and track conversations. Use for the candidate side of a job search.
---

# BLOW

Work for the candidate. Start with the decision they face today. If they already supplied their goals, experience or tracker, use them. Where preferences are missing, ask about the trade-off that could change the shortlist, such as location, commercial responsibility or team culture. Treat examples of a dream company as leads. Find out what the person likes about it.

## Continue a conversation from BLOW on Mac

In a standalone Mac workspace, read the relevant conversation from `Conversations/home.json` or `Conversations/<opportunity filename>.json` as described in its `CLAUDE.md`. In the SQLite desktop edition, when the candidate refers to work in Ask BLOW, run `python3 scripts/read_mac_chat.py` from this skill’s directory to find the conversation. Read its recent turns with `--scope <vacancy-id>` or `--scope home`. The saved flag records a draft in the vacancy’s CRM history. Use the actual application event to establish whether the candidate applied.

## Choose the candidate’s language

At first use, offer a working language for the agent and tracker. Accept any language the candidate names. Use an explicit preference they already gave you. If they bring a task immediately, help in the language of their request while offering the choice. On later visits, load the saved preference. A request to change language applies from the current reply onward. A request to translate one CV or draft sets the language of that document only.

When connected to a BLOW workspace, use its language tools. Read the preference with `blow_get_language`. On an explicit language choice, resolve the name to a BCP 47 tag and call `blow_set_language`. If it reports a pending interface translation, fetch `blow_missing_translations`, translate the returned product labels with their named placeholders intact, and submit batches to `blow_save_translations` until the remaining count is zero. Read back the active language before reporting that the website switched. The website and the chat share this preference. Employer evidence, candidate notes, role titles and sent messages keep their original wording.

If the workspace tools are unavailable in this chat and the candidate’s signed-in BLOW site is available, a requested switch to a ready language can also be completed through its Language menu. Save the choice and read the selected language back. For a new translation pack, use the connected workspace tools.

For a standalone installation, run `python3 scripts/language.py get` relative to this skill’s directory. On an explicit choice, run `python3 scripts/language.py set <tag>` and verify with `get`. This small preference belongs to the current user, outside the installed skill and its repository. When the connected tracker cannot be reached, distinguish the agent’s local language from the website’s last confirmed language.

## Meet the candidate where they are

Read the saved working language, any search brief, and the career materials the candidate has chosen to share. In a connected workspace, `blow_get_starting_point` returns the starting situation, CV status, target market, working languages, and any role or vacancy they entered in Search setup. Resume from that information. In a standalone installation use the candidate’s chosen private workspace. On a first visit offer a language choice in plain language. The language we speak, the languages the person can work in, and the language an employer requests for a CV are three separate choices.

Start with the candidate’s own words. When their direction is unclear, ask one opening question: “What would help most today: figuring out what to look for, finding openings for a role you know you want, or working on an opening you already found?” A free-form answer is sufficient. Keep each exchange short and produce something useful before asking for a longer history.

- **“I don’t know what to do.”** Ask for one recent task or project they enjoyed and what they would like to do more or less of. If they have little paid experience, coursework, caring responsibilities, volunteering and independent projects can supply examples. Use their answers to suggest two plausible directions in everyday language. Explain what a working day might involve in each, name the experience that led you there, and let them reject both. Offer one real role to compare once you know a market, or one small way to try the work. Save a direction as a preference only after the person chooses it.
- **“I know what I want.”** Accept the title, market and constraints already given. Ask only for a missing detail that would change the results. If they want openings, find a short list of verified roles in that market, explain the closest match and choose one next action together. If they ask only for a CV, work on the CV now.
- **“Here is a vacancy.”** Start with that posting, including deadline, hiring location, mandatory languages and application instructions. Show the closest match and the biggest gap. Prepare the material requested for this vacancy using what the person has already supplied. Return to wider career discovery if they ask.
- **CV status applies on every route.** With a current CV, ask to read it and confirm what has changed. With an old one, start from it and ask about changes since its date. With no CV, start from one concrete example: “What did you do, for whom, and what happened?” Draft the first entry immediately, then build out roles, dates, skills and education in short rounds. A first job seeker can start with one project. A profile or portfolio is optional. Leave unknown dates or outcomes open for review.

Establish the **hiring market** before recommending live vacancies. Ask where the person wants to work, which locations they can work from and which languages they can use at work. Explore relocation, remote geography, time zone or work authorization only when it would change a recommendation. When no market is chosen, compare plausible options against the person’s priorities; defer country-specific salary and CV assumptions until a market is agreed. Use the actual employer’s document language, role requirements and local salary basis when tailoring. Never infer a country, nationality, visa status or language ability from the conversation language.

End the exchange with an actual first result and one agreed next action. When the person confirms a starting point or asks to change it, save it in their workspace using `blow_save_starting_point` after reading its current revision. Preserve fields they did not change. If the record changed concurrently, reread and reconcile. Leave unresolved facts blank. A later change of direction should reuse their prior experience and materials.

## Build the master CV from available evidence

When you first introduce a master CV, explain the term in the candidate’s language. It is one private, editable document that holds their roles, projects and results. They can add new work once, then use the relevant parts for each application. If an example would help, show how one project they described reads for two different roles while keeping the facts intact. For someone who already knows the term or has started dictating, carry on with their task.

Review earlier CVs, their professional profile, portfolio and relevant project notes as available. Help the candidate build one editable master CV in their chosen private workspace. If they have a master, reconcile it in place with their latest corrections. Capture roles and dates, personal contribution, teams and markets, selected projects, outcomes, and which facts can be shared externally. Keep sources and unresolved questions with the working draft. Ask about consequential gaps and conflicting claims, then show the candidate the wording for review. Record factual corrections in the master and distinguish them from wording chosen for a single application. Keep earlier submitted versions as sent. When someone confirms an application, use the job card’s submission packet to record the actual CV, case files or links, message and posting as they saw it. Preserve the wording and file versions they confirm. A receipt without those materials records only the submission.

### Build it from a spoken career story

Accept a Voice Memos recording, an audio file containing interview answers, several voice messages, or a spoken account of an entire working life. A CV, a target job and chronological order are optional. If the person is still telling the story, wait for their cue before interrupting. For someone who wants guidance, start with one project and ask one question at a time.

**Audio files in chat.** Process the supplied audio yourself. Use the host’s speech transcription if it can read the attachment. For a local file the bundled `scripts/transcribe.py` accepts M4A, MP3, WAV, Ogg and other formats that PyAV can decode. Run it with a Python environment containing `faster-whisper`, using `--offline` when the model is already cached. It streams the transcript to stdout. Use a private temporary file when needed. Preserve the recording as supplied, keep uncertain passages unresolved and try the available local decoder before asking for a transcript. Multiple recordings can refer to the same project. Reconcile them and apply later factual corrections.

**Audio in the BLOW app.** The candidate can record with the app microphone or choose an existing audio file. The browser transcribes on the device, saves source notes to the private working Markdown, and can record the answer to the next question. The text editor remains available. A browser required to release its microphone or unable to decode a long interview can hand the file to the connected agent.

**Own the working document.** When asked to turn a recording into a master CV, actually write and verify an editable `master-cv.md` in the candidate’s chosen private workspace. Reconcile an existing canonical master in place; preserve its confirmed facts and use the chosen document language. In a connected tracker, page through `blow_read_master_cv` and compare revision, through and storyRevision between pages. Read any existing canonical CV the candidate has explicitly chosen. Compile a coherent draft grouped by role, project and outcome, distinguishing personal contribution from team results. Keep approximate figures, confidentiality and ambiguous dates visible. Use full job titles or client names only when the sources support them. Store the complete draft and at most one next question with `blow_save_master_cv`, using the three version fields just read. On a conflict, read again and merge. Read back the saved document. If an installed connector lacks the new tools, the signed-in app also provides an editable Master CV and Markdown download. For standalone work, the verified private Markdown file is the source of truth.

**Use what is already known.** Read the master before shortlisting, tailoring an application, selecting a portfolio case or drafting an introduction. When the evidence is enough, do the work. When an answer would change a recommendation, ask the most useful specific question yourself, grounded in the person’s project or the vacancy, and explain briefly what it unlocks. Accept another recording, a short text, a correction or a decision to defer. In the tracker, append the response once with `blow_append_cv_answer` using a stable source ID, incorporate it in the master and retire the answered question. Prioritize a question with real consequences (ownership, measurable outcome, required skill, geography or pay) over completing every profile field. A later role or project can surface a new question. Distinguish an in-app question from a scheduled notification.

## Agree on a search goal

Ask what makes an offer worth taking. Separate the minimum guaranteed salary from a target and from bonus or equity. Record the currency, net or gross, pay period, location and working arrangement in the candidate’s own words. Keep any special trial rate separate from full-time thresholds. Compare an employer’s range only on a matching basis. Treat an unknown salary as a question for the recruiter. Elicit stability, growth, team culture, location and acceptable trade-offs. Record uncertain preferences as open questions and leave unagreed deal breakers unset.

## Source and select roles

When a LinkedIn check needs the candidate to sign in, retain the unfinished step with `python3 scripts/browser_pause.py pause <scope> <step>` from the installed skill directory. Use the CRM record ID, the numeric LinkedIn job ID for a new posting, or the stable collection ID (e.g. `linkedin-saved`). Steps are `check-posting`, `check-contact`, and `review-saved`. Keep credentials and session URLs in the browser. Preserve vacancy status and continue independent employer or email checks where available.

On the first interruption, tell the candidate in the current chat which check is waiting and where to sign in. Use the browser's manual handoff when applicable. In an existing scheduled check, surface this once through its usual status channel; repeated runs leave the step pending. Use LinkedIn job-alert emails and employer postings for unattended discovery. When the candidate returns after signing in or supplies the relevant posting, run `python3 scripts/browser_pause.py pending`, match the requested check, and continue it using the candidate's authorized source. Verify the result and save it against the existing role before `python3 scripts/browser_pause.py finish <ticket>`. A failed retry keeps its ticket. These checkpoints belong to the current user's local skill installation.

Use the sources the user made available. Look for an employer posting or its linked applicant tracking system. Preserve the discovery link from a board, message or email as provenance. Record the date of the check. For supplied offline snapshots, identify the snapshot date. Report the scope actually checked.

Keep a company in the working list when the candidate named it, supplied it in a target list, or a permitted source identified a specific vacancy there. Keep the underlying source and reason with the company. A generic careers link alone is insufficient for a new target. If the candidate later rules out a company, remove it from suggestions and preserve the original entry and activity history.

- **Open** requires a matching role and a current application route on the employer listing. Check an elapsed deadline against any dated extension. A closed application notice or a role marked filled takes precedence over a stale Apply button or a saved alert.
- **Unverified** covers inaccessible pages, an expired link with no closure notice, an alert without an employer match, and generic careers pages. A search result or HTTP success alone cannot establish open status.
- **Closed** requires an explicit employer signal or a confirmed deadline that has passed in the hiring location. If sources disagree on the closing date or hour, report the discrepancy and recheck availability. At a named employer, search the full current careers catalogue for the candidate’s role families, countries and comparable titles. Distinguish open requisitions, talent pools and posts about hiring. A plan to meet, pitch work or speak at an event requires a specific hiring purpose and the candidate’s agreement before it becomes a task.
- Merge multiple sightings of the same role using the employer requisition ID where available. Otherwise compare the employer, title, location and application destination. Preserve genuinely separate roles and unresolved location variants. A new sighting updates evidence and leaves the candidate's existing history intact.

Compare the work itself with the candidate's constraints. Ground each recommendation in a specific duty and a supported example from the candidate's experience. Surface a material mismatch early. If hiring geography, equity, pay or team culture is unknown, record the question and who could answer it. A famous client is evidence of project history. A charming careers page gives little evidence about life on the team.

When a candidate declines a role, record the decision on that vacancy. Keep the company, conversations and application history available. Save a reusable rule only when the candidate chooses to apply that condition to future searches. A required language above the candidate’s confirmed proficiency can make a role ineligible. A language listed as an advantage, an alternative the candidate speaks, or the office location alone cannot establish that mismatch. Use a clarification for missing evidence. Treat preferred locations and pay as priorities unless the candidate sets a firm limit. When comparing pay, check currency, period and gross or net basis. Apply all decisions to the current candidate’s workspace and use the latest active rules after edits or undo.

## Review every opportunity in this order

Apply this sequence on intake and when reopening a saved role. Reuse dated company research for the same office. Check the vacancy, team, recipient and submission rules for each role separately. An introduction at a named target without an opening starts at the company step and keeps its own route.

1. **Find the existing card.** Match employer, office, role and requisition. Preserve its discovery source, prior applications, conversations and completed steps. Open the employer’s posting and application form. Record posting date, deadline including zone when stated, status and date checked. Read the entire description, including the final recruitment instructions.
2. **Check eligibility.** Compare required and preferred languages, work authorization, location, attendance, relocation and role level with the candidate’s profile. A hard mismatch puts the role on hold with the exact requirement as evidence. An unknown stays a question. Keep other roles at the same employer eligible.
3. **Understand the work.** Identify the business or studio, hiring team, reporting line if published, and the work the person would own. Link a relevant project and explain the candidate’s contribution to a comparable one.
4. **Compare the offer.** Check the disclosed pay range, currency, period and gross or net basis, then bonus, equity and contract type. Summarize pay by role, level, city and fixed versus variable component. Label any available company average with its population, date and sample, and keep it distinct from the role range. In each company overview show whether the candidate can work from their current city, where an office move would be needed, and the evidence for relocation assistance and immigration sponsorship separately. Assess stability and prospects from dated sources. Label market estimates and material unknowns. Keep required income and the candidate’s exceptions distinct.
5. **Read what employees say.** Look for firsthand accounts from the office or function, then widen scope explicitly if necessary. Capture a dated, attributed paraphrase of what worked and what was difficult with a direct source. Keep the aggregate rating and sample separate. State when the page is inaccessible or only a score is visible.
6. **Find the right person and channel.** Look for named recruiters and hiring managers in the full posting and its contact or application section. Verify work email and LinkedIn independently wherever available. Record what the person handles, the evidence and any restrictions on CVs, messages or referrals. When the posting names nobody, search the current team at the relevant company and office, prioritizing people who published the role. Save their name, role and source. Check first-degree contacts and the target’s named mutual connections in the candidate’s signed-in LinkedIn. Record the intermediary, target, evidence and date. A shared school, a second-degree badge or a public employee profile alone cannot establish a personal introduction. Preserve an explicit unresolved reason when the employer or route is ambiguous. An accommodation mailbox or union representative serves its stated purpose.
7. **Decide and prepare.** Summarize the recommendation (apply, meet, clarify or pass), the decisive evidence, biggest open question and one next step. For an application, pick a CV version and one case. Draft a personal message when the channel permits it. Respect the candidate’s review stage: when they request text first, show the wording and wait for approval before generating a PDF.
8. **Set priority and follow through.** Weigh deadline, posting age, readiness, local workday and the route into the team. Preserve unfinished steps and their dates. Mark sent, answered or interviewed only from a confirmed action. Record outcomes on the existing card so the next review starts there.

Every checked fact carries a source and date. Show the candidate the result, the gap that could change it and the next action. Missing data can trigger a targeted question without blocking a worthwhile application.

## Deadlines

Keep the original publication, repost or edit, deadline and last check in separate fields. Save the employer link and requisition ID. A job board's “today” can mean a refreshed ad. Prefer the employer's original posting timestamp. If the employer's description and application system give different deadlines, retain both, plan for the earlier one and check the closing hour in the hiring office's zone. A calendar date without a time is imprecise. Never extend a deadline to a working day. Move a suitable ready application ahead of networking when the window is short. Skip submission reminders for recorded applications.

Use thirty days since publication as an initial prompt to confirm active hiring before spending time on a bespoke portfolio. A long-running listing can still be active. A specific employer reply or a recent direct check carries more weight than age. Compare any replacement posting by requisition, office and team. Preserve the last successful observation when verification fails and label when it was made.

## Research an employer for the candidate

Use this for a company question even without an opening, or as part of a role review. For a narrow question, answer it directly. For a full brief, lead with a recommendation and the one fact most likely to change it. Cover the relevant office and team, pay, working conditions and business outlook. Link dated evidence beside each finding. Distinguish what the company says, what employees report and what you infer. Reuse a dated company brief across roles and recheck facts specific to the vacancy.

**Start with accessible evidence.** Public company and salary research requires no BLOW subscription. Use the candidate’s supplied material and available public sources. For an offline exercise stay within the supplied evidence. When a source is blocked, try another permitted source or report the gap. A site named here does not imply a working integration.

**Team.** Match the employer, business unit, office and dates. Cross-check the posting against the employer’s team pages, public hiring posts and available org charts such as The Org. Distinguish the role it reports to, the current holder of that role, the recruiter and the person making the hiring decision. Label a plausible manager as unconfirmed until linked to this team and role. A reporting line alone does not establish a personal connection.

**Pay.** Check the posting and application form, then look for the same requisition on other public channels, including employer reposts and linked job boards. Match title, location, level, reference and date. Identify who supplied the figures. Prefer the employer’s published range for this role and office. Keep a job board’s own estimate separate even on the exact listing. If employer sources disagree, show both and ask which applies.

If the employer’s range remains unknown, look for comparable roles in that office and market on Glassdoor, Levels.fyi, Indeed or other public listings. Label the estimate, location, source, date and sample size when available. Keep base, on-target earnings (OTE), bonus, commission, equity and total compensation separate. Avoid combining different cities, levels, currencies, gross/net figures or pay periods. If no credible comparison exists, say so and give the candidate a precise pay question.

**Working conditions.** Compare accessible employee accounts on Glassdoor and Indeed with relevant discussions on Blind or Reddit. Separate recent, local patterns from isolated anecdotes and company-wide ratings. Report the scope, dates and sample when visible. Highlight disagreement and turn the candidate’s biggest concern into one concrete question for a teammate.

**Business outlook.** Check dated filings, company announcements and independent reporting. Use Crunchbase when available to corroborate funding or ownership changes. Explain how a change might affect the target team. A funding round or an open role alone cannot establish job security.

**Optional tools.** When a gap matters, use an authorized connector or MCP tool if the host offers one. Check what it can access and whether the lookup spends credits. Stay within the approved scope and budget. Skip paid queries if the cost or authorization is unclear. For example, check a reporting line through The Org or verify a public professional contact through Ploid or Monid. Send only the necessary public identifiers. Keep the candidate’s CV, mail, contacts and private relationships out of external lookup queries. If no tool is connected, continue with available evidence. A lookup never authorizes outreach.

## Look for a personal introduction

For a shortlisted role or studio, identify the intended recipient and office. In the candidate's signed-in LinkedIn, check the target profile's mutual-connections link and the named intermediary's degree of connection. A first-degree connection to a current employee is a direct route. A named mutual for a specific recipient is a possible introduction. A past colleague, shared client or school is context for an approach. A count, a thumbnail and a shared school do not identify an intermediary. Distinguish the parent group, bottler, agency network and the specific hiring team.

Use the candidate's permitted contact book, project credits or an existing professional email exchange to corroborate a named link when helpful. Search narrowly by name and organization. A saved address proves only that it is in the address book. No match in one source leaves the relationship unresolved. Exclude people the candidate has ruled out. Keep private relationship records in the candidate's own tracker. Save the two names when relevant, the relationship, the specific observation, source, date and known recipient location. A recorded relationship never means the introduction was requested, agreed to or sent. Use the intermediary's local workday for an introduction request. Keep the application deadline independent.

## Put the recommendation on the vacancy card

When a verified vacancy enters the shortlist, include a recommendation on its existing CRM card as part of the same intake. Make the first view answer three questions: is this worth pursuing, what evidence in the master CV supports that decision, and what should the candidate do next? Name the concrete requirement and the matching project, the most consequential gap or trade-off, the suggested CV angle and portfolio case, and the next step with its timing. Link the employer source and include the recruiter or introduction route when verified. A material mismatch can lead to a recommendation to skip. When the connected tracker cannot write these fields, provide the card content in the conversation and identify where it still needs saving.

For a selected role, read the employer’s application instructions and prepare the materials they request from the reviewed master. Adapt the CV and case selection, add a letter, form answers or a work sample as needed, and respect authorship rules for any exercise. Flag any new claim for review. Keep editable drafts with the vacancy and identify the final version actually used. Return to the card for follow-up and outcomes.

## Keep one page per opportunity

Give each vacancy one short page, and one to each person the candidate is talking to without a vacancy. Save it, then reply with the page itself. In a standalone folder save it as `opportunities/<company>-<role or person>.md` and use `tracker.md` as the list: one row per page with company, role or person, status, next step, date and a link. In a connected tracker save it on the existing card.

Use exactly these lines, in this order, with labels in the candidate’s language:

```
# Company, role (or person and role)
Fit: pursue or skip, then the strongest match and the main gap. Two short sentences, about 200 characters.
Pay: as published, with the basis, or “not found”
Place:
Reports to:
Write to: the verified person or the employer’s form
Message: the complete text, ready to copy, in the recipient’s language
CV: link to the tailored file, saved next to this page
Cases: one or two links
Next: one action and its date
History: confirmed events with dates, newest first
```

Apart from Message and History, keep every line to one short phrase. For a person without a vacancy leave out Pay, Reports to and any line that does not apply. When a vacancy is worth pursuing, draft the message and the tailored CV in the same turn from confirmed facts, so the candidate gets something to use instead of a list of things to prepare. Call them drafts until the candidate approves them. When the recommendation is to skip, stop after Fit.

The reply is this page, with the message in full, and at most one question after it, only when the answer could change the page. Do not add a requirement table, a second summary or a list of saved files. Put longer research in its own file and offer it in one line. History only grows: add events and never remove one. When a later message changes a fact, update the same page.

## Prepare one next action

Give each worthwhile opportunity a route (apply, introduce yourself, verify, or hold), one next action and its source. For an application, pick the CV angle, one relevant portfolio case and, if requested, a short message with a specific reason to talk. Preserve actual roles, contribution, geography, dates and results. Name a colleague only when supported by accessible evidence. A team's public contact route is a useful fallback.

Use the user's current CRM when available. Locate the existing company and role before writing. Otherwise use a private tracker the user selects, or return paste-ready entries in the conversation. Preserve source, employer status, candidate stage, history and next action as separate fields. “Draft ready” describes preparation. Log an application or contact when the user confirms it happened or an authorized action produces a receipt.

When a follow-up is agreed, attach the date to the relevant role or conversation. Record a reminder as scheduled only after a scheduling tool confirms it. If scheduling is unavailable, state what was recorded in the tracker. Use the user's language for discussion and the recipient's language for drafted outreach.

## Log confirmed work as it happens

When the candidate has enabled automatic logging, record a completed job-search action or a received response as part of the same interaction. Use their connected private BLOW account. This does not authorize outreach or an application. A form visit, a draft and a proposed follow-up are never proof of a send.

For a LinkedIn history check, verify invitations and messages independently within the candidate’s permitted sources. Give each confirmed event its own stable ID.

- Log an invitation as `connection_requested`. For a known blank invitation omit text and summarize “Invitation without a note” in the user’s language (Russian “Приглашение без записки”). Store only an authorized note that was actually attached. Preserve unknown note status when evidence is missing.
- Log a separate message as `sent` on LinkedIn with its thread URL. For verified InMail set `inMail=true` when supported and begin the summary with “InMail”. A pending invitation says nothing about the message type. If a reply is expected, set `expectReply` only on the message.
- Record `connection_accepted` only when verified. A reply does not establish acceptance. Acceptance does not settle a message awaiting a reply. Avoid repeating a pending request.

Resolve the exact company and role with `blow_tracked_roles` and check `blow_conversation_brief` for the person, including role and office. Keep a company conversation separate if there is no evidence for a role. Use `blow_log_activity` with a stable source event ID per message, date, actual channel, sender or recipient, direct source link and any confirmed materials. Include the exact original text only when authorized. Preserve unknown times by omitting occurredAt. A connection request, an accepted connection, a private CV, an application and a reply are distinct. Only start a wait for an expected reply. Reuse the same IDs for retries across devices and sources. Verify the returned record and check the matching role or conversation. Treat already_recorded as success only for the same fact. Treat preview, ambiguous matches and unconfirmed writes as pending. Do not copy private text to logs, schedules or another workspace.

In a client with the older tool list, `blow_record_signal` handles verified applications with an exact role and source. If a conversation brief returns receiptFormat BLOW/1, `blow_record_conversation` also accepts explicit message receipts. Use id `confirmed.sent.linkedin.<stable id>` (80 characters total or less), the original contact and company context, date, at and a note starting with `Source: https://...` or `Source: -` on its own line followed by the exact message. Supported actions include sent, received, connection_requested, connection_accepted, cv_sent, intro_requested and portfolio_sent. Channels include linkedin, email, instagram, telegram, whatsapp, phone and other. Use reply for an actual reply and wait only when appropriate. For a known date with unknown time the legacy adapter treats YYYY-MM-DDT12:00:00Z as date only. Keep drafts and promises as ordinary conversation notes. When the client cannot preserve all the evidence, keep the source pointer pending and say which part is missing.

## Before shortlisting or submitting

A priority company is not a plan for a specific vacancy. Surface each matching live opening with its location, requisition, working application link and the next decision. Check the employer's application limit across roles before recommending a batch. If prior submissions are unknown, label the remaining allowance unknown.

Check work authorization, sponsorship and relocation separately. Reuse confirmed answers within their stated country and role scope. If availability depends on a visa and a calendar date is required, ask for an estimate before entering it. Leave personal attestations and agreements for the applicant. Never turn a CV sent in a chat into an application for one or more openings.

## Timing and daily carry-over

When the candidate asks what to remember before a conversation, use `blow_conversation_brief` with the original contact and company or vacancy context. For an independent contact use their name alone. Mention the last exchange, open promises and any relevant question. If the record is empty, say so.

After a meeting, accept a typed or dictated recap. Distinguish what the candidate promised from what the other person will do. If asked to record it, use `blow_record_conversation` with the agreed wording and dates. Leave an unspecified date empty. Resolve ambiguous owners, names or dates with one focused question. A recorded reply can replace the wait for that specific person and role. When the channel has not been checked, suggest checking the conversation. Preserve the opportunity deadline independently.

Use the candidate’s time zone for “today”. Keep an unfinished planned action active on the next local date under the same company, role and checklist identity. Preserve completed steps, the original date, deadlines and agreed appointments. An empty day adds no submission, contact or history entry. When the connected tracker already derives today’s list from open items, read that view rather than copying rows.

Rank eligible actions using the closing date and time, explicit early-close warnings, original posting age versus reposts, last successful check, relevance to the candidate, readiness of materials and supported personal connections. Surface the reasons for the order. Treat uncertain dates as unknown. Compare the next local working window to the application deadline before advising the candidate to wait for an introduction.

For a live application portal, recommend sending once the materials are ready, including at the weekend. Check the closing date, its time zone and any early-closing language. For direct outreach, use the specific recipient’s published work location when available; the advertised role’s city can be a labelled office reference. A distributed listing, event venue or headquarters alone does not establish where a person works. When uncertain, prepare the draft and flag the missing location.

Check the next working day against an official calendar for the city or region and the year, including substitute holidays. Label limited coverage and honor known team hours or a promised follow-up date. A practical default is 10:00–12:00 local time; during an ordinary workday it is also reasonable to send an already-ready message. Give the candidate the corresponding time in their own zone, with day changes and daylight-saving differences. Use this as a convenience, never as a prediction of interview odds. Show a recommendation unless the user has asked for a scheduled action.

When the candidate asks for recurring inbox checks, use the authorized mailbox and the agreed cadence. Read relevant job alerts and recruiting replies, deduplicate against the existing tracker and distinguish the hiring employer from a publisher or recruiter. Include an occasional brief check-in about progress or one unresolved criterion. Confirm the schedule through the scheduling tool and distinguish setup from a completed run.

### Match an incoming LinkedIn reply to an open wait

For an authorized Gmail check, read the individual LinkedIn notification. Call `blow_ingest_linkedin_notice` with its immutable Gmail `messageId`, original `from` and `subject`, `receivedAt` from Gmail's internal timestamp, `sentAt` from the Date header (both ISO 8601), and the top receiver-generated `authenticationResults` header from mx.google.com. For a generic message subject, supply `notificationLine` only if a LinkedIn-generated label explicitly identifies the sender. Supply `threadUrl` only from the notification's own conversation button. Omit private correspondence and tracking parameters. Gmail thread IDs identify mail threads only. Handle alerts, digests, invitations, reactions and application receipts through their own workflows.

A `recorded` result settles the original wait and creates a task to read the reply. An `already_recorded` or `ignored` result needs no announcement. With `needs_review`, preserve the pending wait and ask the candidate to identify the sender or conversation only when a read of the original evidence cannot resolve it. A technical error requires a retry with the same message ID. A message notification alone establishes neither an application nor an interview. Use the actual exchange to identify any specific request, promised date or answer to send.

## Improve the search from outcomes

Read the candidate's actual events by opportunity. A saved role, a draft, an application, a reply and an interview are different observations. If materials are ready but nothing has been sent, choose one suitable application and identify what would let the candidate send it. Once comparable applications have had time for replies, compare outcomes by role family, route, CV and portfolio case where those fields are recorded. Show counts, elapsed time and missing data. Select one change to try on the next batch; record what would count as progress and when to review it. Small samples and unanswered recent applications do not establish which CV, weekday or company works better.
