# preference-dpo

![Rufous-tailed jacamar](assets/logo.png)

Score a preferred/rejected response pair against a reference policy. Return the DPO loss and gradient to the policy log-ratio.

Inputs in order: policy_win, policy_lose, ref_win, ref_lose, beta. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_preference_dpo(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
