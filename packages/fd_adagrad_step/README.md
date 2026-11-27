# adagrad-step

![Eurasian sparrowhawk](assets/logo.png)

Accumulate squared gradients and normalize each parameter update by its own history.

Inputs in order: weight, grad, accumulator, lr. Outputs in order: updated, next_sum.

Import this module into a Blyx program and call fd_adagrad_step(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
