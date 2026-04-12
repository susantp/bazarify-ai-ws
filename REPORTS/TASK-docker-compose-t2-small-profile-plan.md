# Plan

- keep the memory limits from the prior small-instance retune
- reduce service CPU caps to fit a true `1 vCPU` host budget
- leave the largest CPU share with `frankenphp` and a modest share with `postgres`
- update deployment notes from `t3.small` wording to `t2.small`
- verify the compose file with `docker compose config`
