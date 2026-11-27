# logistic-loss

![Blue-and-yellow macaw](assets/logo.png)

Compute stable binary cross entropy from logits and its derivative. Supply binary or soft targets in [0,1].

Inputs in order: x, target. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_logistic_loss(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
