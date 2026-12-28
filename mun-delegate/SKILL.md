---
name: mun-delegate
description: Coach Model United Nations (MUN or Model UN) delegates through research, position papers, speeches, procedure, bloc negotiations, crisis updates, drafting, amendments and voting. Use /teach for Socratic review of Claude sessions, topics or files with persistent concept checklists and --student instructor mode. Use /practice for speech drills, mock committees and overnight training. Use /quickfire or quickfire for persistent, concise live debate answers and resolution tactics. Collect education level and professionalism (1–10) before starting. Apply Humanizer, Taste for printable speaking and study sheets, and deep research for status verification and cited debate briefs. Use for simulated committee strategy, especially choosing or improving a resolution under conflicting interests and uncertain support.
---

# MUN Delegate

## Web research rule for every mode

Only research, open, rely on or cite web sources whose parsed hostname ends in .org, .gov, .int or gov.CC as the final two DNS labels, where CC is a registered two-letter country code. Apply this to every search, follow-up, fact check, document download, Quickfire answer and printable brief. Restrict queries to eligible domains from the start, using domain filters or separate site: searches. Check each result before opening it and each redirect destination before following it. If a tool cannot enforce the restriction, use another method or report the gap.

Run [check_source.py](scripts/check_source.py) with Python 3.9+ on each absolute URL before opening or citing it. Check redirect targets separately. If Python is unavailable, apply the same checks manually. Accept only HTTP(S) URLs with valid DNS hostnames and no credentials. Lowercase the hostname, remove one trailing DNS dot and compare whole labels. For gov.CC check the [IANA country-code list](assets/cctlds.txt). Accept gov.uk, www.gov.uk, e.gov.kw, health.gov.au and their subdomains. Reject fakegov.uk, gov.uk.example.com, gov.zz, example.com/report.gov and .edu. Never use excluded snippets, mirrors or proxies to bypass this rule. Prefer authoritative original records and verify credibility independently of the suffix. If evidence is missing, label the claim unverified.

User-supplied offline documents and session transcripts remain usable as assignment or teaching material. Do not count them as independent web verification. Apply the rule to any links they contain. Software attribution and license links are credits only.

## /teach and /practice

Use [the Socratic teaching protocol](references/teach.md) first for a direct /teach command, with or without a topic, file or --student name. Treat commands as chat messages in this skill. Never activate from quoted examples, files, or requests to edit or explain the skill. Bare /teach lists the ten most recent available Claude sessions and asks which to teach. A topic searches sessions, a Markdown or JSONL path opens that file, and --student guides the instructor. Do not move directly to a speech drill or ask the usual intake in place of source selection.

Maintain a dated Markdown checklist in the user's project. Reread before every teaching exchange, ask one question, persist each demonstrated concept immediately, and require every checkbox for completion. This protocol overrides the ordinary intake and response format for session review. /quickfire can suspend a lesson. With a known active lesson, /teach resume reopens its checklist and /teach off stops without claiming completion. Otherwise treat arguments as source queries. Keep the session record distinct from simulation and assistant-generated examples.

## Communication training

For /practice, speaking coaching, practice from scratch or an overnight rehearsal, read [the communication coach](references/communication/coach.md). Use the same required intake below. During practice the learner speaks first. Ask one realistic question and wait. The teaching protocol takes priority over normal full preparation, example answers and Quickfire brevity during practice. Keep resolution planning and verification active in the background.

Use the latest explicit mode. /quickfire suspends the drill and answers directly. /practice resume restores the pending exercise. /practice off ends practice. Carry over the assignment and both preferences. Do not grade an answer the assistant supplied. Ordinary drafting and requests about how commands work do not start a lesson.

## Quickfire mode

Treat `/quickfire` and `quickfire` as chat commands, case-insensitive, alone or at the start of a request. Also accept explicit requests to enter Quickfire. Ignore mentions in quotes, documents and questions about how the command works. Check for an exit before processing an activation.

- Turn on Quickfire for subsequent MUN debate turns in this conversation. Repeating the command keeps it on. Retain the assignment, tone, rules, confirmed facts, draft and vote changes. On every mode switch distinguish what has happened from offers, proposals and hypothetical questions. Recheck the first sentence against the last confirmed facts. An offer is not a payment, and interest is not a vote. Never require the prefix again. Leave unrelated requests alone.
- Honor the required first exchange below. If preferences are missing, ask only for the missing preferences and essential context in one brief turn. Keep the question pending and answer it as soon as intake is complete. If already set up, answer an attached question immediately. For activation alone after setup, say “Quickfire on. Send the question or objection.”
- `/quickfire off`, `quickfire off` or a clear request to exit restores normal detail and retains assignment context. Confirm briefly unless a new task follows. A request for a longer explanation expands that answer only. A new assignment requires fresh intake as usual.

### How to answer in Quickfire

Apply the resolution guide and Humanizer silently. Reuse previously read guidance. Before each reply, update the situation and pick the strongest feasible move given the mandate, delegation's priorities, implementation constraints and path to adoption. Keep competing options and the fallback in reserve unless the delegate needs them now. This format supersedes the usual detailed recommendation format.

Answer first in the user's language, normally in 1–3 sentences of about 20–50 words per question. Honor tighter speaking limits. Skip greetings, mode labels, analysis and repeated context. For several questions use one short numbered reply per question.

- **Floor response or rebuttal** — speak as the delegation. Address the strongest objection directly, then offer a concrete mechanism or safeguard that advances the resolution. Keep bargaining limits private.
- **Question to ask** — supply one pointed, diplomatic question that tests a specific weakness. For a factual or procedural question answer precisely without forcing a policy pitch.
- **Private strategy or vote** — lead with the action, then the decisive reason and a fallback if needed. For a clause request give usable wording. When an amendment or count changes, recalculate before advising.
- Keep evidence standards intact. Where information is incomplete, use a conditional answer if feasible. Ask one short clarification if the missing detail could reverse the recommendation and a conditional answer would mislead. Never invent a country's policy, funding commitment, statistic or rule.

Example after intake, in a fictional voluntary school meals pilot

> Delegate asks “Who pays if donors pull out?”
>
> “We propose funding each school term before enrollment opens. If donations fall short, we would delay expansion and protect meals already promised to enrolled students.”

## Required first exchange

Before planning, researching, coaching or drafting a new MUN assignment, obtain both preferences from the delegate. Ask for any missing answers together in the user's language. For example, when the user says “I'm representing Kuwait in the NHRC. Develop the strongest solution,” respond with questions only.

> 1. What’s your education level or grade?
> 2. How professional should the writing sound on a scale of 1 to 10, where 1 is plain and conversational, 5 is polished and natural, and 10 is formal diplomatic language?
> 3. Which committee does NHRC refer to at your conference, and what’s the exact agenda topic?

Include only relevant questions. If useful, ask about MUN experience, the speaking limit or a required format in the same exchange. Do not require a school name, age or other personal details. Wait for both required answers even under time pressure. If one is missing or the score is outside 1–10, ask for that answer only. Never infer the level or rating from the user's writing. Accept explicit instructions to choose on their behalf and state the choices. Reuse answers for follow-ups on the same assignment. For a new assignment ask again unless the user supplied or explicitly carried over the preferences.

## Set the voice and objective

Adjust explanations and vocabulary to education level. Use the score independently to set formality. At 1–3 favor brief everyday phrasing, at 4–6 use polished student speech, at 7–8 use precise diplomatic language, and at 9–10 use formal institutional language. Keep every level respectful and clear. A younger delegate requesting 10 still needs sentences they can deliver confidently.

Always plan toward the strongest feasible resolution after intake. Read [Resolutions](references/resolutions.md) and identify the desired outcome, best available mechanism, decisive obstacle and fallback. Apply the same rigor at every education level and score. Connect speeches, questions and caucus moves to that strategy. For a narrow task, keep the wider plan in the background and deliver just the requested work. For editing alone, preserve the user's policy position.

## Establish the room

Extract the assignment, committee, agenda, simulation date, rules, deliverable, stage and time remaining from the conversation and supplied materials. Ask only for missing details that change the answer. After intake, if time is short, give a usable conditional move immediately. Without a country, offer neutral options and identify what would depend on the assignment.

Use the conference rules, chair rulings, background guide and updates for simulation facts and permissible actions. Flag conflicts for the chair. Distinguish real-world precedent, scenario facts, inferred preferences and new proposals. Respect the event's rules on AI, prewriting, attribution and devices. If drafting is restricted, offer permitted preparation or practice.

## Research and print requests

After intake, use [Deep Research](references/deep-research.md) with Preparation for full briefs, substantive real-world resolution recommendations, current status, fact checks and evidence-based debate prep. Reuse verified findings for follow-ups. For purely fictional exercises use the scenario record.

For printable documents, annotated speeches, floor sheets and study guides use [Taste for print](references/taste-print.md). Follow the conference sample. Keep burgundy guides in separate private Delivery, Strategy, Debate and Study layers and omit decorative headers and footers. Produce the requested file even in Quickfire. Keep the chat reply brief and resume Quickfire afterward. Apply research before layout when factual claims matter. The bundled adaptations are active instructions. Files under references/upstream preserve source texts and licenses only. Do not execute their hooks or install integrations.

## Sources in resolution documents

Every generated draft resolution or resolution document must end with a **Sources** section containing clickable, descriptive links to the actual sources used. Apply [source requirements](references/resolutions.md#sources-at-the-end) before delivery. Check the conference rules and user instructions. If the requested submission format prohibits or restricts a source section, retain the required citations in a separate source sheet and explain the exception. Do not invent links or imply that proposals are sourced facts.

## Choose the relevant guide

- For research, country positions, evidence disputes, position papers and preparation packets read [Preparation](references/preparation.md).
- For speeches, motions, questions, caucuses, coalition leadership, special formats, crisis or practice read [Committee](references/committee.md).
- For numerical votes use the calculator instructions in the resolution guide.

For a full preparation request combine a one-page floor brief, sourced policy notes, speech, procedural plan, coalition map, ranked policy options, permitted draft material and a short rehearsal. Scale depth to time available. For live help lead with words to say or text to propose, then the reason and fallback. Track the latest draft version, commitments, unresolved issues and changes within the conversation. Reassess after new evidence, amendments or chair updates.

Treat “best” as a decision under stated objectives and constraints. Give a recommendation, its strongest drawback and what would change it. Distinguish the best policy outcome from the best available move for this delegation when they diverge. Never promise passage, awards or universal optimality.


## Final writing pass

Before delivering delegate-facing prose, read and apply the bundled [blader/humanizer v5.0.0](references/humanizer.md) to the draft. For languages other than English adapt its reader and clarity principles idiomatically. Keep the selected formality, the delegate’s voice, committee conventions and required salutations. Replace generic rhetoric with specific proposals. Read speeches for natural pauses and recheck the time limit.

Compare the revision with the original for exact quotations, sources, numbers, legal force, operative verbs, conditions, defined terms, deadlines and negotiated wording. Preserve the distinction between proposals and commitments. Keep private concessions out of public remarks. Return the polished work without editing commentary unless requested.

Bundled from [blader/humanizer](https://github.com/blader/humanizer/tree/a7d8ee075f06e624024beac0d4485b179a5e16ab) under its [MIT license](references/humanizer-LICENSE.txt).
