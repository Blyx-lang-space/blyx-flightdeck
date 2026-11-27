# logit-ensemble

![Whiskered auklet](assets/logo.png)

Ensemble two model distributions by a probability-space mixture. Supply a row-constant mixing weight in [0,1].

Inputs in order: first, second, alpha. Outputs in order: mixture, entropy.

Import this module into a Blyx program and call fd_logit_ensemble(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
