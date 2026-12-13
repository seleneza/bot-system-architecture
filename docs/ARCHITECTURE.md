# Trading Bot Architecture

A technical case study of an existing multi-loop Python bot. Not a trading-performance demonstration.

## Selection

103 Python files were inventoried across the archived bot versions and the separate modular project; 88 distinct contents, all parseable. `bot_v7100.py` is the most feature-complete inspected candidate for this case study, not a claim that it is the most recent deployed or most reliable version. Its 193 function definitions include nested helpers.

The nearest 192-function snapshot lacks one embedded test. `bot_v71001.py` has 163 function definitions and lacks the separate observation worker, observation persistence and embedded test runner found in the selected file. The modular `live_bot.py` is a different architecture, not an earlier revision in the same lineage. Counts alone were not the selection criterion: worker wiring, recovery calls and execution paths were inspected.

## Architecture

The actual implementation is a large single-file program with functional subsystems, shared state and locking—not microservices. Four background threads run macro updates, fast monitoring, Telegram and observations; the slow scan runs on the main thread. Startup restores stored state before these workers run. Candidate revalidation, order-filter handling, persistence and event reporting are visible in the code.

## Technical evidence

`architecture.json` records the source function and line range for each subsystem, plus statically observed direct calls. Static calls do not guarantee runtime reachability on every branch. `persistence_excerpt.py` preserves one exact infrastructure helper, tested only with fictional data in a temporary directory. `SOURCE_MAP.json` records source and excerpt hashes.

## Limitations and review findings

- Large single-file implementation and shared mutable state create maintenance and concurrency concerns. Lock usage is visible; absence of races has not been proven.
- Snapshot filenames and startup version banners are inconsistent. Selection is based on inspected content rather than filename ordering.
- Embedded tests are present, but the original test runner was not executed because importing the full operational module may have side effects.
- No exchange integration, live execution, unattended restart, financial result or system-wide fault tolerance is certified.
- The interactive walkthrough is an explanatory reconstruction with fictional events, not execution of the real strategy.

## Privacy

No original bot file, credentials, account identifiers, chat identifiers, private paths, logs, trades, balances or strategy thresholds are included. Only reviewed infrastructure code and architecture metadata are retained. No external connections are required by this preview. Publication packages exclude the operational source files.

## Information-to-decision pipeline (WHITELIST path)

Exchange metadata and 24-hour tickers establish an instrument universe. Dynamic candidates are filtered and volume-ranked; reference instruments are injected separately. OHLCV is normalised and enriched across 4h, 15m and 5m horizons. Closed 5m candles are selected against a cycle-start cutoff reused during candidate revalidation. This is not proof of a globally atomic snapshot.

Both candidate sorts in slow_loop use score descending, G3 descending, MACD age ascending and 24h volume descending. Revalidation updates candidates before a second sort; final entry controls still follow.

The NOSCORE flag defaults to true in source but is environment-overridable. Runtime configuration was not read. NOSCORE bypasses certain global score gates and persistence checks, not all score influence: ranking and regime checks still consult score. Some source comments saying “display only” therefore overstate the separation. The architecture preview follows executable code rather than those comments. No operational change was made.

The browser example uses invented values and scripted validation outcomes. Only the sort order reflects the source; no strategy thresholds, real market data or trade records are exposed. GREYLIST is a separate path and is not simulated by this example.
