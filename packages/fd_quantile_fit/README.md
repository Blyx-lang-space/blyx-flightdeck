# quantile-fit

![Pallid harrier](assets/logo.png)

Train conditional quantiles with pinball loss. Supply a quantile between zero and one. Use zero subgradient at a tie.

Inputs in order: x, target, tau. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_quantile_fit(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
