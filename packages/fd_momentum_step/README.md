# momentum-step

![Major Mitchell's cockatoo](assets/logo.png)

Advance weights and their velocity with classical momentum 0.9. Supply the learning rate as an input.

Inputs in order: weight, grad, velocity, lr. Outputs in order: updated, next_velocity.

Import this module into a Blyx program and call fd_momentum_step(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
