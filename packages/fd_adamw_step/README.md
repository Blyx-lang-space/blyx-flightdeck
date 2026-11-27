# adamw-step

![Bohemian waxwing](assets/logo.png)

Apply AdamW with decoupled decay, beta1=0.9 and beta2=0.999. Pass bias denominators 1-beta^step and nonnegative second moments.

Inputs in order: weight, grad, moment, variance, lr, decay, correction1, correction2. Outputs in order: updated, m, v.

Import this module into a Blyx program and call fd_adamw_step(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
