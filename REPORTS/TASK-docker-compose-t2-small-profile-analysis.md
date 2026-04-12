# Analysis

- The previous compose retune assumed a `t3.small`-class host and raised both memory and CPU caps.
- The actual deployed host is `t2.small`, which means:
  - memory increases are still useful (`2 GB` total)
  - CPU must remain budgeted around a single vCPU
- The current stack still benefits from the memory relief versus `t2.micro`, but the CPU limits needed to be pulled back to avoid overcommitting a 1 vCPU host.

## Interpretation

- This correction is not a rollback to micro-survival settings.
- The right target is:
  - keep the memory gains
  - reduce total CPU caps back to a modest `t2.small` profile
