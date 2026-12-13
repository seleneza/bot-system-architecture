# Bot System Architecture

## Operational purpose and my role

**Taking a complex automation project from information flow to monitored execution.**

I built and refined a personal bot iteratively with AI assistance, coordinating data collection, filtering, ranking, revalidation, monitoring and recovery. This case demonstrates my ability to structure a complex special project and make its logic inspectable. Its relevance to business operations is the design approach; it is not presented as a deployed SME solution or evidence of trading profitability.

![Fictional demonstration](screenshots/english-overview.png)

## Live demonstration

[Open the interactive demo](https://seleneza.github.io/bot-system-architecture/) · [All case studies](https://github.com/seleneza)

Runs with fictional data; no live accounts or operational systems are connected.

**From incoming market data to a reviewable decision pipeline, continuous monitoring and persisted state.**

A technical case study of an existing Python bot I built iteratively. This repository presents the construction of the system: its workers, information flow, candidate selection, execution boundary, observation modules and recovery mechanisms. It does not present investment performance.

[Architecture notes](docs/ARCHITECTURE.md) · [Source map](SOURCE_MAP.json) · [Interactive demo source](index.html)

Use the live demo above, or download the repository and open **index.html** in your browser. It is self-contained and requires no account, API key or network connection. GitHub's file viewer shows source code rather than rendering the page.

## What this project demonstrates

- Turning heterogeneous information into structured decision inputs.
- Coordinating workers that operate at different rhythms.
- Separating initial eligibility, ranking, fresh-data checks and final authorisation.
- Preserving state and recording observations independently of execution.
- Building a remote operator interface through Telegram.
- Reviewing actual implementation rather than relying on version labels or comments.

## Architecture of the real implementation

The selected source is **bot_v7100.py**. It is a large single-file program with functional subsystems, shared state and locks—not microservices. Static inventory covered 103 Python files with 88 distinct contents. The selection reflects inspected feature coverage, not proof of the latest deployment or operational reliability.

```mermaid
flowchart TD
    S[Startup: restore saved state] --> W[Start four background workers]
    W --> M[Macro context]
    W --> F[Fast position monitoring]
    W --> T[Telegram control]
    W --> O[Observation worker]
    S --> L[Main thread: slow scan]
    D[Exchange metadata, tickers and candles] --> M
    D --> L
    M --> C[Shared market context]
    C --> L
    L --> E[Eligible candidates]
    E --> R[Initial ranking]
    R --> V[Refresh and revalidate]
    V --> R2[Rank again]
    R2 --> G[Final entry controls]
    G --> X[Execution adapter]
    X --> P[Persist state and record events]
    F --> X
    T --> X
    X --> O
```

The diagram summarises observed responsibilities. It is not a claim that every transition occurs on every cycle or that the runtime has been integration-tested here.

## How information becomes a choice

1. **Capture:** exchange instrument metadata, 24-hour tickers and OHLCV candles.
2. **Structure:** numeric conversion, an instrument universe and closed-candle selection using a cycle cutoff.
3. **Enrich:** trend, momentum, volatility and volume indicators across multiple horizons.
4. **Filter:** data validity, market context, eligibility and position-related controls.
5. **Rank:** score descending, G3 descending, MACD age ascending, then 24-hour volume descending.
6. **Revalidate:** refresh all shortlisted candidates and rank the survivors again.
7. **Decide:** apply final entry controls before reaching the exchange execution boundary; a rejected candidate can yield to the next one.

**An implementation detail worth making explicit:** NOSCORE defaults to enabled in source but can be overridden by the environment. It bypasses certain score gates, while score still influences ranking and regime checks. Some comments describing it as “display only” are broader than the executable behaviour. Runtime configuration was not inspected.

## Evidence included

| Artifact | What it establishes |
|---|---|
| `index.html` | Interactive architecture and fictional candidate walkthrough |
| `architecture.json` | Compared versions, source function locations and direct internal calls |
| `persistence_excerpt.py` | One exact, reviewed infrastructure helper from the original source |
| `SOURCE_MAP.json` | Source and excerpt hashes for provenance |
| `tests/test_persistence.py` | Isolated tests of file replacement and failure handling |
| `docs/ARCHITECTURE.md` | Selection rationale, implementation boundaries and findings |

The candidate demonstration preserves the observed sort order. Validation outcomes are scripted fictional examples; it does not execute the original strategy. The original trading bot is neither imported nor run by these tests.

## Verify locally

```bash
python3 -m unittest discover -s tests -v
```

Tests use temporary files and fictional values only. They verify the isolated persistence helper, not full-system restart or exchange integration.

## Privacy and scope

No operational bot, credentials, account/chat identifiers, private paths, real messages, trading history, balances or strategy thresholds are included. The only copied executable source is the reviewed persistence helper. The rest is documentation and a fictional browser demonstration.

No profitability, savings, race-freedom or production-grade fault tolerance is claimed. Shared mutable state and the size of the original script remain relevant maintenance concerns.

Related project: [Telegram Operations](https://github.com/seleneza/telegram-operations) focuses on the operator interface; this case study explains the wider system.
