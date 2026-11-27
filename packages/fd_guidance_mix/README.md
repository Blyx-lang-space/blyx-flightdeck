# guidance-mix

![Common snipe](assets/logo.png)

Apply classifier-free guidance and report the RMS size of the conditional correction relative to the unconditional prediction.

Inputs in order: conditional, unconditional, strength. Outputs in order: guided, rms.

Import this module into a Blyx program and call fd_guidance_mix(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
