# subway-sign-releases

Downloads for a small LED subway departure sign. Nothing to install here.

- **Firmware releases:** signed firmware images and `manifest.json`. The sign checks `releases/latest/download/manifest.json` and installs only images signed with its key.
- **`schedule` release:** `schedule-<stop>.json`, the next 48 hours of scheduled departures at one platform. `.github/workflows/schedule.yml` rebuilds it hourly from the MTA's supplemented GTFS (planned work included); the sign uses it to fill gaps in the realtime feed.

The firmware source is kept elsewhere.
