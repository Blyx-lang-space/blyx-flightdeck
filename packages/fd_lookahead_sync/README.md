# lookahead-sync

![Pheasant-tailed jacana](assets/logo.png)

Synchronize fast and slow weights at a caller-selected Lookahead boundary and measure the correction.

Inputs in order: fast, slow, alpha. Outputs in order: next_slow, correction.

Import this module into a Blyx program and call fd_lookahead_sync(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
