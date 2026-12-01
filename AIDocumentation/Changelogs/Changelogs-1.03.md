# Changelogs 1.03

**Project:** FypSampleApp | **Date:** 01‑12‑2026 | **Commits:** 10 | **Files touched:** 14

## Summary
Renamed AI folder, added AI documentation folders, fixed SonarQube permissions, integrated SonarQube via Docker, migrated user storage to PostgreSQL with session cookies, updated CI/CD pipelines, and added database and monitoring configurations.

## Changes

| **What changed** | **Date** | **Before** | **After** | **Description** |
|---|---|---|---|---|
| `.gitignore` (file), modified | 26‑11‑2026 | _not present_ | `kubectl` | Added kubectl to ignore, prevents accidental commits. |
| `.gitignore` (file), modified | 26‑11‑2026 | _not present_ | `cmds.txt` | Added cmds.txt to ignore, prevents accidental commits. |
| `.gitlab-ci.yml`, modified | 27‑11‑2026 | _not present_ | `TEST_DB: \` | Added test database and jar directory variables for isolated testing. |
| `deployment.yaml` (replicas), modified | 26‑11‑2026 | `3` | `2` | Reduced replicas from 3 to 2 for lower resource usage. |
| `deployment.yaml` (env), modified | 26‑11‑2026 | _not present_ | `added` | Added environment variables for DB and session configuration. |
| `package.json` (dependency), modified | 26‑11‑2026 | `express` | `cookie-session` | Added cookie-session for session management. |
| `package.json` (dependency), modified | 26‑11‑2026 | _not present_ | `pg` | Added pg for PostgreSQL database support. |
| `package.json` (dependency), modified | 26‑11‑2026 | `express` | `express` | Kept express at same version for compatibility. |
| `server.js` (dependency cookie-session), modified | 26‑11‑2026 | _not present_ | `cookie-session` | Added cookie-session for session management. |
| `server.js` (dependency crypto), modified | 26‑11‑2026 | _not present_ | `crypto` | Added crypto for password hashing. |
| `server.js` (dependency pg), modified | 26‑11‑2026 | _not present_ | `pg` | Added pg for PostgreSQL database connection. |
| `server.js` (job build), modified | 26‑11‑2026 | _not present_ | `not present` | Removed in-memory user storage, replaced with database. |
| `server.js` (stage test), modified | 26‑11‑2026 | _not present_ | `not present` | Added health check endpoint for testing. |
| `.github/workflows/pushtogitlab.yml` (pushtogitlab.yml), added | 26‑11‑2026 | _not present_ | CI pipeline | Mirrors GitHub repository to GitLab |
| `AIDocumentation/Securityremediation/ghostfile.txt` (ghostfile.txt), added | 01‑12‑2026 | _not present_ | CI pipeline | File used for CI pipeline configuration. |
| `AIDocumentation/Testcases/ghostfile.txt`, added | 01‑12‑2026 | _not present_ | CI pipeline | File for CI pipeline test cases |
| `app-env-patch.yaml`, added | 26‑11‑2026 | _not present_ | Environment Configuration | Sets environment variables for database and session settings in the fyp-sample-app container. |
| `grafana/provisioning/datasources/prometheus.yaml`, added | 26‑11‑2026 | _not present_ | Prometheus datasource | Configures the Prometheus data source for Grafana |
| `postgres.yaml`, added | 01‑12‑2026 | _not present_ | PostgreSQL Setup | Configures PostgreSQL with a ConfigMap, Service, and StatefulSet for a Kubernetes deployment. |
| `postgres.yaml.bak`, added | 01‑12‑2026 | _not present_ | Kubernetes Resources | Contains Kubernetes resources for setting up a PostgreSQL database with a ConfigMap, Service, and StatefulSet. |
| `prometheus-values.yaml`, added | 26‑11‑2026 | _not present_ | Monitoring Configuration | Contains configuration for Prometheus server and related components in a Kubernetes environment. |
| `docs/Changelogs-1.01.md`, removed | 01‑12‑2026 | file existed | n/a | File deleted. |
