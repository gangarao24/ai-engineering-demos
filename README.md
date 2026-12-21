# AI Engineering Lab · V Ganga Rao

**12 interactive demos** covering document processing, data quality, retrieval and applied machine learning. [LinkedIn](https://linkedin.com/in/ganga-rao) · [GitHub](https://github.com/gangarao24)

**[Launch the interactive portfolio →](https://gangarao24.github.io/ai-engineering-demos/)** · [Automated checks](https://github.com/gangarao24/ai-engineering-demos/actions)

[![Underwriter Assist flags a $5,000 discrepancy between a requested $85,000 limit and an $80,000 vehicle schedule](walkthrough.svg)](https://gangarao24.github.io/ai-engineering-demos/#demo-1)

### Try it in 30 seconds

Open a project below or [download the standalone demo](https://github.com/gangarao24/ai-engineering-demos/raw/refs/heads/main/index.html) and open it in your browser. All twelve projects run locally without installing packages or signing in.

1. **[Underwriter Assist](https://gangarao24.github.io/ai-engineering-demos/#demo-1)** · Change the limit from 85000 to 80000 and run again. The discrepancy clears. Remove the limit to see how missing evidence is handled.
2. **[Claims data quality](https://gangarao24.github.io/ai-engineering-demos/#demo-2)** · Enter a duplicate ID. Compare the row audit with the accepted total.
3. **[Root cause analysis](https://gangarao24.github.io/ai-engineering-demos/#demo-3)** · Search for `database timeout`. Inspect the supporting incident and the suggested diagnostic step.

### For engineers

[Implementation](index.html) · [Scenario tests](test.js) · [Desktop and mobile checks](test_demo.py) · [Design decisions](#design-and-scope)

These are small, deterministic demonstrations using fictional inputs. Each includes an engineering note explaining which part of the original workflow it illustrates.

| Demo | What to try | Technique demonstrated |
|---|---|---|
| [01 Underwriter Assist](https://gangarao24.github.io/ai-engineering-demos/#demo-1) | Change the policy limit | Sentence ranking, sheet row parsing and reconciliation |
| [02 Claims data quality](https://gangarao24.github.io/ai-engineering-demos/#demo-2) | Duplicate a claim ID | Rejects, warnings and control totals |
| [03 Root cause analysis](https://gangarao24.github.io/ai-engineering-demos/#demo-3) | Enter database timeout | Incident retrieval with evidence |
| [04 HR call assistant](https://gangarao24.github.io/ai-engineering-demos/#demo-4) | Add a fictional email | Pattern masking and queue selection |
| [05 Issue classification](https://gangarao24.github.io/ai-engineering-demos/#demo-5) | Enter order invoice | Ambiguity detection |
| [06 Knowledge Q&A](https://gangarao24.github.io/ai-engineering-demos/#demo-6) | Ask about travel receipts | Ranked policy excerpts |
| [07 Unified support search](https://gangarao24.github.io/ai-engineering-demos/#demo-7) | Search for quota | Ranking across ticket, wiki and cloud sources |
| [08 Ticket routing](https://gangarao24.github.io/ai-engineering-demos/#demo-8) | Enter router account | Human escalation |
| [09 CAD process selection](https://gangarao24.github.io/ai-engineering-demos/#demo-9) | Choose three different predictions | Voting and disagreement |
| [10 Wafer fault detection](https://gangarao24.github.io/ai-engineering-demos/#demo-10) | Raise tolerance to 12 | Outlier detection |
| [11 Safety boundary](https://gangarao24.github.io/ai-engineering-demos/#demo-11) | Change position to 60 | Simulated boundary event |
| [12 Survey insights](https://gangarao24.github.io/ai-engineering-demos/#demo-12) | Add a comment about speed | Topic frequency by response |

## Design and scope

The project registry in index.html pairs each scenario with its input schema, computation and interpretation. Each run returns a status, evidence fields and an optional warning. The browser renders results as text. The URL fragment selects a project, for example #demo-3. Inputs stay in memory.

These independent teaching examples use synthetic data. No employer code, production records, live AI agents, commercial models or cloud integrations are included. Text vectors use binary token presence. Sheet rows are simple comma-separated values without quoted cells. Vision examples begin with simulated predictions. Never use the examples for real insurance, privacy or equipment decisions.

## Tests

Run `node test.js` from this directory for all 12 scenarios and ten additional checks. Optional browser checks use `python -m pip install playwright`, `python -m playwright install chromium` and `python test_demo.py`. The browser script also creates preview.png.

