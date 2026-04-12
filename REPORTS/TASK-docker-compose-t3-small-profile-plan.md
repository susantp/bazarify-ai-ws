# Plan

- raise the production compose memory and CPU caps conservatively for a 2 GB / low-cost small-instance host
- give the largest lift to `frankenphp`, `queue-worker`, and `postgres`
- keep small supporting services modest
- raise PHP memory limits to match the new container caps
- update the deployment README from `t2.micro` survival framing to `t3.small` breathing-room framing
- verify the compose file with `docker compose config`
