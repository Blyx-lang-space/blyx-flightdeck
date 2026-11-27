# rope-pairs

![Green wood hoopoe](assets/logo.png)

Rotate even and odd feature pairs with supplied sine and cosine tables and backpropagate to the input pair.

Inputs in order: even, odd, cosine, sine, grad_even, grad_odd. Outputs in order: out_even, out_odd, dx_even, dx_odd.

Import this module into a Blyx program and call fd_rope_pairs(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
