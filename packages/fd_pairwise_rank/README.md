# pairwise-rank

![Golden-headed quetzal](assets/logo.png)

Train a pairwise ranker on preferred and rejected scores and return both gradients.

Inputs in order: winner, loser. Outputs in order: loss, preferred_grad, rejected_grad.

Import this module into a Blyx program and call fd_pairwise_rank(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
