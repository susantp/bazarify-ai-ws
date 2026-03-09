# Last Reconciliation Scan

## Timestamp
- 2026-03-09 22:24:16 +0545

## Repository Structure Summary
- Governance workspace: `/Users/apache/techbizz/bazarify-ai-ws`
- Authoritative existing brain components confirmed:
  - `INDEX/`
  - `MAP/`
  - `MEMORY/`
  - `TASK.md`
  - `last_commit.txt`
  - `MEMORY/.memory-baseline`
- Sibling application repositories detected in current environment:
  - `/Users/apache/techbizz/bazzarify-app`
  - `/Users/apache/techbizz/bazzarify-consumer`
  - `/Users/apache/techbizz/bazzarify-vendor`
  - `/Users/apache/techbizz/bazzarify-docker`

## Languages Detected
- TypeScript
- JavaScript
- PHP
- CSS

## Frameworks Detected
- Expo
- Expo Router
- React Native
- Next.js
- React
- Laravel 12
- Laravel Octane
- Pest
- Vite

## Major Modules Detected
- Mobile app (`bazzarify-app`)
  - Route groups: `app/(guest)`, `app/(public)`, `app/(private)`
  - Major modules: `auth`, `core`, `order`, `cart`, `product`, `user`, `account`, `vendor`, `categories`, `marketing`, `checkout`, `payment`, `home`
- Consumer BFF (`bazzarify-consumer`)
  - App Router API surface under `src/app/api/v1`
  - Major modules: `core`, `auth`, `category`, `product`, `cart`, `order`, `user`, `marketing`, `vendor`
- Vendor web (`bazzarify-vendor`)
  - Route groups: `src/app/(guest)`, `src/app/(auth)`
  - Major modules: `core`, `auth`, `product.management`, `order.management`, `marketing`, `vendor`, `dashboard`, `guest`
- Backend API (`bazzarify-docker/src/backend`)
  - Laravel module domains: `AuthManagement`, `Consumer`, `Core`, `Marketing`, `OrderManagement`, `ProductManagement`, `Vendor`
  - Test layout: root `tests/` plus per-module `tests/`

## Tooling Summary
- Mobile, consumer, and vendor repositories use Bun-managed JavaScript/TypeScript workflows.
- Vendor and consumer are Next.js App Router applications.
- Mobile uses Expo with `expo-router`.
- Backend uses Composer, Artisan, Pest, Pint, PHPStan, and containerized Laravel Octane runtime.

## Drift Notes
- Current ecosystem repository names use the `bazzarify-*` prefix in sibling application repositories.
- The governance workspace remains `bazarify-ai-ws`.
