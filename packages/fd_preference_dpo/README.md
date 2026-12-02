# preference-dpo

![Rufous-tailed jacamar](assets/logo.png)

Score a preferred/rejected response pair against a reference policy. Return the DPO loss and gradient to the policy log-ratio.

Inputs in order: policy_win, policy_lose, ref_win, ref_lose, beta. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_preference_dpo(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.

<!-- blyx-installation-check -->
## Check the installation

After extracting the Nest archive, run this command from the directory containing `vendor/`. The check uses the Blyx 0.2.3 general native toolchain.

```sh
blyxc native-run vendor/fd_preference_dpo/verify_install.blyx
```

On success it prints `fd_preference_dpo: installation checks passed` and exits with status 0. A failure prints its check number and description on standard error and exits with status 1. The cases exercise the graph signature, an operation, result tensors and shape errors.

To call the 7 checks from your own Blyx test program, import `vendor::fd_preference_dpo::verification` and call `fd_preference_dpo_verify_install()`. The function returns zero on success or the first failed check number. Pass the number to `fd_preference_dpo_check_name(code)` to retrieve the description.

Call `fd_preference_dpo_graph(rows, width)` to get the emitted StableHLO as a string, including its final newline. Both dimensions must be between 1 and 1,048,576 inclusive. An out-of-range dimension returns an empty string. The streaming API `fd_preference_dpo(rows, width)` remains available.

The [Blyx framework editor source](https://github.com/Rahulchaube1/blyxxxx/tree/framework-editors-2026.12/editors/frameworks) also documents the editor editions.

<!-- /blyx-installation-check -->
