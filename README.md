# Event System 2.0 — Pixel Edition

Python + Kivy + SQLite offline storage + optional Supabase cloud synchronization.

## Build an Android debug APK with GitHub Actions

1. Upload the **contents** of this folder to the root of a GitHub repository.
2. Make sure the hidden `.github/workflows/build-apk.yml` file is included.
3. Open **Actions → Build Android APK → Run workflow**, or push to `main`/`master`.
4. Wait for the workflow to finish.
5. Open the successful run and download the `event-system-2.0-debug-apk` artifact.

The workflow uses Ubuntu 22.04, Java 17, Python 3.10, Buildozer 1.6.0 and Cython 0.29.34.
It performs a Python syntax check before starting the Android build and fails if no APK is produced.

## Important configuration

- `main.py` is the Buildozer entry point.
- `Main(2).py` is kept identical for manual/Pydroid testing.
- `buildozer.spec` defines Android packaging requirements.
- `assets/` contains the supplied visual assets.
- `supabase_schema.sql` defines the cloud tables and row-level security policies.

Cloud authentication and synchronization remain disabled until you configure a real Supabase project URL and publishable/anon key in both Python entry points, then run `supabase_schema.sql` in that project's SQL editor.

Never place a Supabase `service_role` key or OAuth client secret in the APK or repository.

## What this package does not claim

A successful GitHub build confirms that the APK was packaged. It does not by itself verify live Supabase credentials, provider OAuth configuration, account isolation on multiple devices, or all app screens on a physical Android device. Those require configuration and device testing.
