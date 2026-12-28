# MUN Delegate
- If your conference states no AI, its up to you. This skill was made to initially let your AI agent take over your role, and to make your job only speaking. Your choice

An agent skill for Model United Nations delegates. Research your assignment, compare resolutions, rehearse speeches and practise answering objections.

## Install

With Node.js and npm installed, run this from your project folder to install MUN Delegate for all supported agents in the project.

```sh
npx skills add saifoojoestar/mun-delegate --all
```

The [Skills CLI](https://github.com/vercel-labs/skills) uses a shared skills folder where possible. It may skip agent-specific folders that don't exist yet. If your agent is skipped, initialize it in the project and rerun the command.

For a global install, append `-g`. Eve and PromptScript require project installation.

**Manual installation**

Download [MUN-Delegate-Pack.zip](MUN-Delegate-Pack.zip) and extract the `mun-delegate` folder into your agent's skills directory.

## First session

Start a new conversation in your agent and ask it to use the skill.

> Use the mun-delegate skill. I represent (country) in the (your council) Council. My topic is (topic). Help me prepare for (when).

For a new assignment, the coach asks for your education level and preferred formality from 1 to 10. Include your conference rules, agenda and speaking time if you have them.

## Research sources

Draft resolutions include a Sources section with clickable links. If a conference prohibits it, the skill prepares a separate source sheet and keeps the submission within the conference format.


MUN Delegate accepts .org, .gov, .int and government domains ending in .gov followed by a registered two-letter country code. Examples include [Kuwait Government Online](https://e.gov.kw/) and [GOV.UK](https://www.gov.uk/). The [URL checker](mun-delegate/scripts/check_source.py) uses a bundled list of two-letter domains from [IANA](https://data.iana.org/TLD/tlds-alpha-by-domain.txt). Check the publisher and evidence separately.

## Practice and review

These are chat cues inside the skill. If your client intercepts slash commands, ask the agent in plain language, for example, “Use mun-delegate to run a mock committee.”

| Try this | What happens |
| --- | --- |
| `/practice overnight` | Rehearse for the time you have available. |
| `/practice mock` | Face a simulated committee, then review your performance. |
| `/quickfire Who would fund this proposal?` | Get a short response for the floor. Use `/quickfire off` to exit. |
| `/teach notes.md` | Review a Markdown file one question at a time. JSONL files also work. |
| `/teach transport --student Dana` | Find a matching Claude session and guide another learner. |

Bare `/teach` lists up to ten recent local Claude sessions under `~/.claude/projects/`. Supply a file directly to skip session search. Teaching checklists go in `sessions/teaching/` under the current project. In a Git project with an intended upstream, the skill can commit and push the initial checklist. Say **keep this checklist local** to prevent publication. Progress updates are saved locally.

## Printing

Ask for a clean document and a separate guided copy. The guided PDF uses private Delivery, Strategy, Debate and Study layers. Share only the clean copy. The [print guide](mun-delegate/references/taste-print.md) covers Python, ReportLab, PyMuPDF and local Times New Roman requirements.

Your choice of use regardless of AI being allowed or restricted in the conference

## Sources and licenses

You can use MUN Delegate for any purpose, including commercially. When sharing the original training materials or adaptations, credit [@saifoojoestar](https://github.com/saifoojoestar), link to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and indicate any changes. The Python scripts use the [MIT License](mun-delegate/scripts/LICENSE). Keep the copyright and license notice with copies or substantial portions.

[Copy the suggested credit](mun-delegate/ATTRIBUTION.md) · [Full CC BY 4.0 license](LICENSE)

See the [skill instructions](mun-delegate/SKILL.md), [Humanizer license](mun-delegate/references/humanizer-LICENSE.txt), [upstream materials](mun-delegate/references/upstream/) and [speaking coach sources](mun-delegate/references/communication/upstream/) for attribution and third-party licenses.
