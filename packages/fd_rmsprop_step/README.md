# rmsprop-step

![Great hornbill](assets/logo.png)

Smooth squared gradients with decay 0.99 and update parameters with a scale-adjusted step.

Inputs in order: weight, grad, variance, lr. Outputs in order: updated, next_var.

Import this module into a Blyx program and call fd_rmsprop_step(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
