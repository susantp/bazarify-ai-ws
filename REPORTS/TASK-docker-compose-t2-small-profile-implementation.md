# Implementation

- Updated `/Users/apache/techbizz/bazzarify-docker/docker-compose.yaml`:
  - kept the raised memory caps from the small-instance retune
  - reduced CPU caps back to a `t2.small`-appropriate profile
- Updated `/Users/apache/techbizz/bazzarify-docker/README.md`:
  - documented the profile as `t2.small`
  - clarified that the remaining likely bottleneck after the memory lift is CPU, not memory
