# masked-attention

![Dwarf cassowary](assets/logo.png)

Normalize only unmasked attention scores and propagate through allowed positions. Fully masked rows return zeros. Use a binary mask.

Inputs in order: x, mask, upstream. Outputs in order: p, dx.

Import this module into a Blyx program and call fd_masked_attention(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
