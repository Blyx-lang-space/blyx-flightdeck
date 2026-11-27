# nesterov-step

![Glossy ibis](assets/logo.png)

Advance a momentum buffer and apply the look-ahead gradient used by Nesterov SGD. Momentum is 0.9.

Inputs in order: weight, grad, velocity, lr. Outputs in order: updated, next_velocity.

Import this module into a Blyx program and call fd_nesterov_step(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
