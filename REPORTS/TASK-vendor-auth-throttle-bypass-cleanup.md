# Task Report

## Title
Vendor auth throttle bypass cleanup

## Cleanup
- Kept the bypass local-only and credential-scoped.
- Avoided adding any production or global auth weakening.
- Reused the existing helper path instead of creating a separate fake auth mechanism.

## Operational Rule
- If limiter state was created before this bypass existed, clear it once locally:

```bash
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec -T frankenphp php artisan cache:clear
```

- After that, use the helper commands normally.
