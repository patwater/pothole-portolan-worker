# Running the funnel from Claude Duet

The scheduled funnel (`.github/workflows/funnel.yml`, `scripts/funnel_loop.py`) starts one `claude -p`
invocation per behavior, paid from the `ANTHROPIC_API_KEY` secret. A Claude Duet session needs no key:
the session itself does the behavior's work in its checkout, and `scripts/duet_run.py` does the loop's
bookkeeping around that work, under the same rules.

## Who does what

A Duet session in Anthropic's cloud reaches GitHub but not the open web. On 2026-12-02 its network
proxy refused data.cityofchicago.org, www.idu.gov.co and example.com alike, so `scripts/fetch_source.py`
leaves every source listed there ("blocked by the environment's network policy"). That is correct
behavior, not a fault: the script is the only fetch path, and nothing should route around it.

Fetch never needed a model: its prompt tells the model to run one command and stop. So the work splits
cleanly, and no behavior spends Anthropic API credit any more.

| Behavior | Needs | Where it runs | API credit |
|---|---|---|---|
| fetch | the source hosts, through `fetch_source.py` | GitHub Actions, `funnel_loop.py --fetch-only`, no model | none |
| scout, discover | web search and page reading | Duet | none |
| extract, assess, draft, publish (queue) | only the archives in `sources/` | Duet | none |

The scheduled workflow (Monday and Thursday, 10:17 UTC) is fetch-only: it gives every city waiting on
Fetch one try, commits what it archived, and never sees `ANTHROPIC_API_KEY`. A Duet session then picks
up from the committed archives. The full API-paid loop is still there: start the workflow by hand and
choose mode `full`.

## A Duet run, step by step

1. Start from a clean checkout of `main` on a working branch. Read `CLAUDE.md`, `permissions.yaml`,
   the last three notebook entries and `agenda.md`, as every run does.
2. Ask what is next:

   ```
   python3 -I scripts/duet_run.py next
   ```

   It prints the city, the behavior, the stage and the behavior's prompt from `registry.yaml`, or
   `"behavior": null` when nothing is left. It never picks Fetch; a city waiting on Fetch waits for
   the workflow. It exits 3, with the reason, when `PAUSE` exists, the phase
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
5. Repeat from step 2. Stop at a queued draft, a block, or when the supervisor says so. Push the branch and open a pull request; the supervisor merges it.

## Spend

A Duet session cannot read its own cost. Its ledger rows leave `usd` blank and say so, and its notebook
entries say "no cost is recorded". The daily cap in `permissions.yaml` governs API spend, which
now happens only in a full run started by hand; a fetch-only run records a cost of 0 and is not
stopped by the cap. A Duet run spends the supervisor's Duet usage, so the supervisor sets a Duet budget
when asking for a run.

## Racing the schedule

The workflow and a Duet session both commit to the funnel. A Duet run works on a branch and lands by
pull request, so the two never push to `main` at once, but a scheduled run can advance a city while
the pull request is open. Before opening the pull request, merge `main` and run `duet_run.py next`
again; if the city has moved, the conflict shows in `status.yaml`.
