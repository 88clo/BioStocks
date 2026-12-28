# Proposed additions to the weekly scheduled task (Dec 28 2026), waiting for the owner's OK

Add after step 5 of the weekly task's prompt:

5a. Owner review flags (Today > Review queue). Read the dashboard's review database: mcp__claude-artifacts__db_list with slug
d8b3e194-2cda-458a-b64e-8c64cadd7261, collection data/team/review. For every document with status "flag": research the owner's
note from filings and news, change inputs by a dated patch if the evidence supports it (same rules as step 5), then write the
document back (db_write, path data/team/review/<ticker>), keeping t, note and at, with status "answered", reply (200 characters
or less: what you found and what changed, or why nothing changed) and replied (today). If the tools are missing, list open flags
in the final message.
5b. "Why the market is wrong" lines: for about 30 market_gap names a week (data/consistency.json; book and Top-20 first), write
r.why_mkt (150 characters or less, the concrete reason our first-principles odds differ from the price's, with a source) by
patch; if the market is right, fix our inputs instead and say so.
5c. Independent check: for each of the 20 names in data/audit-sample.json, before reading data/data.json or the dashboard,
rebuild the lead and stage, key efficacy number, cash and debt on one date, and the next dated event from filings; then compare,
write rows[].status (agrees | disagrees | error found), rows[].note and "disagree", append the round to data/audit.json, and fix
confirmed errors by patch.
5d. data/friends.json: update the "line" of any friend holding whose story changed.
Step 2: also read the Dec 28 2026 RUNBOOK sections. Step 5: odds are judged from first principles, never from the price; set
dev_left = 'filing' when a lead's last pivotal has read out. Step 7: after pushing, update the live dashboard artifact
(slug d8b3e194-2cda-458a-b64e-8c64cadd7261) with publish_files. Step 9: add owner flags answered, the independent check and the
number of why-the-market-is-wrong lines written.
