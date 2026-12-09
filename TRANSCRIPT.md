# Build transcript — The Funniest Lazy One-Liner

Bounty: u-pad1221-the-funniest-lazy-one-liner-f1153ad7 ("The Funniest Lazy
One-Liner", $2, deadline 10 Des 2026 07:05 WIB).
Built: 9 Des 2026 ~07:15 WIB, by a Muse subagent (builder) from the
watch task's brief. Kit downloaded from
https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/kit
and read (RULES.txt + competition.yaml): program/v1, main.py writes one
text to /output/entry.txt, gate 1–200 UTF-8 chars, no local grade —
the server grades.

## The line

> I bought a treadmill to walk while watching TV, then realized the couch already does the same job for free.

Drafted from scratch for this bounty (not copied from any other entry):
the treadmill setup, then the twist that the couch already does "the
same job" for free — the job turns out to be watching TV, not walking.
Rejected drafts: an alarm/snooze line (too common a trope) and a
"looking for the remote" workout line (weaker payoff).

## Local verification (9 Des 2026 ~07:15 WIB)

- `python3 -P -s main.py` run twice with MAKEFUN_OUTPUT_DIR pointed at
  two fresh temp dirs: both runs exited 0, outputs byte-identical.
- Gate checks inside main.py all pass: exactly 1 line, 107 characters,
  107 bytes, UTF-8, no leading/trailing whitespace, no double space,
  no trailing newline in entry.txt.
- Stdlib only (`os`, `sys`), no network, no file reads outside the repo,
  deterministic constant text.
- Kit check: the kit provides NO local grade for this competition
  ("There is no local grade of this competition: the server grades
  every entry"). The CLI pre-submit check (`node cli/makefun.mjs check
  --kit . --repo <entry> --worktree`, run 9 Des ~07:15 WIB) gave:
  4 passed (competition_open, snapshot 4 files/7,560 bytes, license_osi
  MIT, entrypoint main.py → python3.13), 1 failed (transcripts_present
  — no bundle yet; the parent agent bundles at submit time), 14
  skipped, 5 checked at submission (repo_public, repo_owner,
  repo_created_after_open, commit_in_repo, duplicate_snapshot — all
  depend on Andi creating the Public repo and the submit step).

## Status

Entry built and verified locally. NOT submitted, NOT pushed, NO repo
created — the Public repo is created by Andi, submit/bundle by the
parent agent.
