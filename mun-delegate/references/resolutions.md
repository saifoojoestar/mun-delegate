# Finding and securing the best available outcome

## Solve before drafting

1. Define the decision and deadline. Are we designing a policy, joining a bloc, merging texts, sponsoring, amending or casting a final vote? Identify who is harmed, the bottleneck, what success would look like and what happens without agreement.
2. Establish the body's powers, the delegation's documented obligations and red lines, and the rules for submission and adoption. Separate negotiable preferences from genuine constraints. If a constraint is inferred, show how the decision changes if it is false.
3. Where choices are open, generate distinct mechanisms targeting the bottleneck. Consider improving an existing program, changing incentives or access, and a staged compromise. Include the status quo. For supplied drafts compare their actual operative provisions by number and version. Look for a hybrid that preserves complementary benefits. If only one text is available, compare it with a specific amendment and the effect of failure.
4. Screen for authority, applicable rights and obligations, severe foreseeable harm, country constraints and procedural eligibility. Repair defects explicitly or exclude the option from endorsement. Record unresolved issues as conditions. Popularity cannot cure an impermissible action.
5. Compare surviving options side by side. Use evidence or clearly labeled judgments for expected impact and reach, distribution of costs and harms, country fit, cost and capacity, speed, accountability, resilience and support. Explain which criteria decide the ranking. Avoid invented probabilities or numerical precision. If weights are requested, expose them, show the calculation and vary decisive weights. Discard clearly dominated options.
6. Test the leader against the strongest objection and a plausible adverse development such as a donor withdrawing, an implementation delay, a minority being excluded or a pivotal bloc defecting. Name a switch point. With deep uncertainty prefer a reversible step that protects the core objective and produces information before expansion.
7. Deliver the preferred package, minimum acceptable deal, exact concession to offer for a specific commitment, first delegation to approach and backup. If nothing clears the constraints, identify the smallest repair, then recommend a permitted procedural or voting alternative. Explain the consequences of abstention versus opposition under the actual rules.

## Sources at the end

For every resolution, include a final Sources section after the last operative clause. Give descriptive titles as clickable links to the specific documents or pages actually used, including the issuing body and date where available. Choose relevant authoritative sources that support the factual premises, country position or existing initiatives. Apply the skill's approved-domain rule to every researched URL and redirect. Do not present proposed actions or hypothetical examples as established facts. Do not fabricate sources, claim to have verified a document you could not access, or use a source merely to fill the list.

For DOCX and PDF, create real hyperlinks with readable link text. For Markdown or chat, use Markdown hyperlinks. Put the section after the resolution, outside the numbered clauses. Follow the conference's explicit source and formatting requirements. If the conference forbids an appended list, make the submission compliant and give the delegate a separate source sheet with clickable links. Explain the exception. If reliable eligible sources cannot be verified, clearly mark the gap as unverified and do not fabricate a link. If it is a fictional or source-free exercise, state that no external sources were used rather than inventing any.

Check each destination, title and relevance. Verify links survive in the final PDF or DOCX and remain usable. Do not delete a source section during styling or export.

## Turn a deal into text

Follow the supplied template for headers, sponsors, signatories, punctuation, numbering and length. Check whether signatures indicate discussion or endorsement. Keep the working paper, introduced draft and adopted text distinct.

Use a short preamble linking verified mandates, prior decisions and the unmet need. Give each operative clause one principal action. Select a verb consistent with the committee's authority and the actor's independence. Identify who acts, how, where, for whom, by when and with what resources. Assign consent, oversight, safeguards, reporting, remedies and review where needed. Check existing programs before creating institutions. Label proposed funding and cost estimates, identify who approves them and provide a reduced scope if contributions fall short.

Illustrative recommendatory clause for a fictional water-access debate, assuming voluntary participation is allowed

> 1. Invites participating municipalities, subject to available voluntary contributions, to pilot accessible water collection points for six months in districts selected through public needs assessments, with participating municipalities asked to
>    (a) consult residents on safe locations and publish a confidential complaints channel,
>    (b) report aggregate changes in median collection time against a pre-launch baseline at months three and six, and
>    (c) review unresolved access complaints with residents before expanding the pilot.

For amendments give draft ID, operation, exact target, replacement language, rationale, votes affected and fallback. Verify amendment deadlines, sponsorship requirements, amendment order and whether sponsor approval has procedural effect. After a merger check definitions, duplicate spending, contradictory commitments, cross-references, missing safeguards and numbering. Circulate a change summary as draft text for the user. Recount support for the final version.

## Count the votes

Confirm quorum, eligible voters, vote type, denominator, threshold, abstention rights, special majorities, vetoes and voting order from the rules. Separate firm, conditional, leaning and unknown votes. Count each delegation once. Run named scenarios for unresolved votes. Do not infer support from a signature or a real-world alliance.

For simple count rules run from the skill directory with Python 3. The positional counts are yes, no, abstain. Specify the denominator and threshold explicitly.

    python3 scripts/votes.py 8 5 2 --base cast --rule majority
    python3 scripts/votes.py 8 5 2 --base present --rule 2/3
    python3 scripts/votes.py 8 5 2 --base membership --members 18 --rule 2/3
    python3 scripts/votes.py 8 5 2 --base present --rule 9

“cast” excludes abstentions. “present” assumes the three counts cover every eligible member present. Majority is strictly over half, fractions are inclusive and integers are fixed minima. The gap assumes a fixed denominator. Rerun with changed counts for switches, especially abstentions. Check special conditions separately. For consensus identify remaining objections and acceptable language directly.

## Worked decision

In a fictional education committee, the delegation requires local consent. Draft A reaches all districts but imposes compulsory participation. B offers a voluntary pilot with no evaluation. A fails the consent test. Seek B plus an evaluation clause and an invitation to expand after review. Offer A's sponsors a role developing expansion criteria in exchange for backing the pilot. If A accepts opt-in participation and can demonstrate funding for wider coverage, reconsider A. If the evaluation amendment fails, weigh B's residual benefits against no agreement.

With 8 yes, 5 no and 2 abstentions under a two-thirds-of-votes-cast rule, 9 yes are needed. Converting one no to yes works. Converting one abstention to yes yields 9 of 14 and still fails. Target an opponent's specific objection first.
