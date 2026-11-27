# adadelta-step

![African quailfinch](assets/logo.png)

Track gradient and update energies for AdaDelta with decay 0.95. Return both histories for the next batch.

Inputs in order: weight, grad, variance, update_energy, lr. Outputs in order: updated, v, u.

Import this module into a Blyx program and call fd_adadelta_step(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
