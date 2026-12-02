# Running the funnel from Claude Duet

The scheduled funnel (`.github/workflows/funnel.yml`, `scripts/funnel_loop.py`) starts one `claude -p`
invocation per behavior, paid from the `ANTHROPIC_API_KEY` secret. A Claude Duet session needs no key:
the session itself does the behavior's work in its checkout, and `scripts/duet_run.py` does the loop's
bookkeeping around that work, under the same rules.

## What a Duet session can and cannot do

A Duet session in Anthropic's cloud reaches GitHub but not the open web. On 2026-12-02 its network
proxy refused data.cityofchicago.org, www.idu.gov.co and example.com alike, so `scripts/fetch_source.py`
leaves every source listed there ("blocked by the environment's network policy"). That is correct
behavior, not a fault: the script is the only fetch path, and nothing should route around it.

So the work splits by what each behavior needs.

| Behavior | Needs the web | Where it runs |
|---|---|---|
| scout, discover | search and read pages | GitHub Actions (cheap: about $0.01 and $0.20 a city so far) |
| fetch | the source hosts, through `fetch_source.py` | GitHub Actions only |
| extract, assess, draft | only the archives in `sources/` | Duet, or Actions |
| publish (Phase 2: queue the draft) | nothing | Duet, or Actions |

Extract, assess and draft are the behaviors on the medium and large model tiers, so moving them to
Duet is where the API spend goes down. A Duet session on a computer with ordinary internet access
(Remote Control on the supervisor's own machine) can run fetch as well.

## A Duet run, step by step

1. Start from a clean checkout of `main` on a working branch. Read `CLAUDE.md`, `permissions.yaml`,
   the last three notebook entries and `agenda.md`, as every run does.
2. Ask what is next:

   ```
   python3 -I scripts/duet_run.py next
   ```

   It prints the city, the behavior, the stage and the behavior's prompt from `registry.yaml`, or
   `"behavior": null` when nothing is left. It exits 3, with the reason, when `PAUSE` exists, the phase
   is not 2, or the tree is not clean.
3. Do that one behavior in the tree, following its prompt exactly as a scheduled invocation would.
   Do not write the notebook or `ledger/costs.csv`; the runner does.
4. Write a short summary of what was done, what was learned and what is next to a file outside the
   repository, then:

   ```
   python3 -I scripts/duet_run.py finish --city <slug> --behavior <name> --stage-before <stage> \
       --message-file <summary file>
   ```

   `finish` judges the tree exactly as the loop judges an invocation: the ownership guard, one stage
   at most, the tests, the validator and the content checks, with the same allowance for a fetch
   that left sources listed. If the work passes, it writes `last_run`, the ledger row, the notebook
   entry, and one commit. If it fails, it changes nothing and exits 1; fix the work and run `finish`
   again. Unlike the scheduled loop, it never discards work and never blocks a city.
5. Repeat from step 2. Stop at a queued draft, a block, a fetch the session cannot do, or when the
   supervisor says so. Push the branch and open a pull request; the supervisor merges it.

## Spend

A Duet session cannot read its own cost. Its ledger rows leave `usd` blank and say so, and its notebook
entries say "no cost is recorded". The daily cap in `permissions.yaml` governs API spend from the
workflow; it does not meter Duet runs, so the supervisor sets a Duet budget when asking for a run.

## Racing the schedule

The workflow and a Duet session both commit to the funnel. A Duet run works on a branch and lands by
pull request, so the two never push to `main` at once, but a scheduled run can advance a city while
the pull request is open. Before opening the pull request, merge `main` and run `duet_run.py next`
again; if the city has moved, the conflict shows in `status.yaml`.
