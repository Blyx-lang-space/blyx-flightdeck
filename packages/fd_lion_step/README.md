# lion-step

![Toco toucan](assets/logo.png)

Use a signed interpolated momentum update and decoupled weight decay. The persistent buffer uses beta2=0.99.

Inputs in order: weight, grad, moment, lr, decay. Outputs in order: updated, m.

Import this module into a Blyx program and call fd_lion_step(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
