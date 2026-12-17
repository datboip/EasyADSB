# EasyADSB

**Your own flight logbook on a Raspberry Pi, feeding ten tracking networks at the same time.**

One command. Every plane that flies over, saved on your Pi. A dashboard you'll actually want to look at.

![EasyADSB Dashboard](screenshots/dashboard-hero.png)

## What It Does

Most feeder setups send your data out and keep nothing. EasyADSB feeds **ten tracking networks** at once and also logs every aircraft you receive to a local database, so you get your own history, stats, leaderboard and replay on top of the live map.

| Network | Type |
|---------|------|
| ADSBexchange | Global unfiltered tracking |
| ADSB.lol | Privacy-focused community |
| FlightAware | Commercial flight tracker |
| FlightRadar24 | Worldwide tracker |
| RadarBox | Aviation data platform |
| TheAirTraffic | Community flight tracking network |
| Ulster Radar | Independent flight and ship tracking network |
| PlaneTrack | Independent flight tracker, commercial with a free tier |
| adsb.fi | Community run, unfiltered tracking |
| Planespotters | Aircraft photos and fleet database |
| tar1090 | Your own local map |

## Quick Start

```bash
# Install Docker
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER && sudo reboot

# Clone and run
git clone https://github.com/datboip/easyadsb.git
cd easyadsb && chmod +x setup.sh && ./setup.sh
```

The setup wizard handles everything — location, service keys, Docker containers. Open `http://<your-pi-ip>:8081` when it's done.

![Setup Wizard](screenshots/setup-first-run.png)

## Features

### Live Map
Interactive Leaflet map with altitude-colored aircraft, real-time heading, 6 map styles, distance rings, reception range overlay, trails, and heatmap.

<p align="center">
<img src="screenshots/dashboard-dark.png" width="48%"> <img src="screenshots/dashboard-light.png" width="48%">
</p>

<p align="center">
<img src="screenshots/dashboard-map-styles.png" width="48%"> <img src="screenshots/dashboard-heatmap.png" width="48%">
</p>

### Flight Logger
SQLite database logging every aircraft position. Configurable sample rate (5-60s), auto-cleanup, CSV/JSON export, and a full REST API.

![Flight Logger](screenshots/flight-logger.png)

### Replay & Live Loop
Replay historical flights with a full timeline scrubber. **Live loop mode** plays the last few hours like a weather radar — loops through history, dwells on live, and repeats.

```
http://<your-pi-ip>:8081/?replay=true&live=true&hours=3
```

### Achievements & Stats
74+ achievements across 8 categories. Leaderboard with time-range filters. Personal records, aircraft type gallery, and activity heatmap.

<p align="center">
<img src="screenshots/dashboard-achievements.png" width="48%"> <img src="screenshots/dashboard-leaderboard.png" width="48%">
</p>

<p align="center">
<img src="screenshots/dashboard-spotter-stats.png" width="48%"> <img src="screenshots/dashboard-type-gallery.png" width="48%">
</p>

### Feed Status & Management
Live indicators for all seven services. Collapsible cards, direct links to your stats, one-click backup from the dashboard.

![Feed Status](screenshots/dashboard-feed-collapsed.png)

## Requirements

- **Raspberry Pi** 3B+, 4, or 5
- **RTL-SDR dongle** (any RTL2832U-based)
- **1090 MHz antenna**
- **Docker** and **Docker Compose**
- Internet connection (Ethernet recommended)

## What's New

### v1.5.1 - Ulster Radar Feed
- New feed: Ulster Radar (ADS-B + MLAT, no sign-up), thanks to @bf22
- Ulster Radar card and live status on the dashboard
- Setup offers any community feed an older install is missing
- Security fixes for the backup service. Please update

### v1.5.0 - Storage Update
- Much less SD card wear: temp files in RAM, logger writes in batches
- New setting to thin old flight data and save about 90% of its space
- Storage warning before your disk fills up
- Real RadarBox status, impossible top speeds fixed

### v1.4.6 - MLAT Fixes, Aircraft Lookup, Update Fixes
- MLAT clients no longer fight over the same port
- New setup option to hide your station on public MLAT maps
- Registration and aircraft type show up on the dashboard again
- The flight logger now updates with either update option

### v1.4.5 - Real Feed Status, New Cards, Dashboard Fixes
- Each feed card now shows its own live connection status
- adsb.fi and Planespotters cards (both were already being fed)
- MLAT Sync and Leaderboard buttons open your own station
- FlightAware My Stats link and claim reminder fixed

### v1.4.4 - TheAirTraffic Feed, Map and Log Fixes
- New feed: TheAirTraffic (ADS-B + MLAT), thanks to @Jxck-S
- Finer map zoom, cleaner history trails
- FR24 log spam removed, container logs capped in size
- Dashboard refreshes properly after updates

### v1.4.3 - Map Fixes, Trail Smoothing, Hostname Access
- Map tiles fixed (CARTO dropped free access, switched to Esri, no API key needed)
- Trail gap detection & speed-glitch filtering
- Dashboard reachable by hostname, not just IP
- Fixed false "update available" notice

### v1.4.2 - Performance Fixes, Live Dwell, UI Polish
- Instant dashboard stats, fixed calendar cache
- Real-time live dwell aircraft
- Redesigned scrubber, other UI polish

See [CHANGELOG.md](CHANGELOG.md) for full history.

## Documentation

| Doc | Contents |
|-----|----------|
| [API Reference](docs/API.md) | All 27+ logger REST endpoints |
| [Advanced Setup](docs/ADVANCED-SETUP.md) | Manual Docker config, existing credentials |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Common issues and fixes |
| [Configuration](docs/CONFIGURATION.md) | Ports, services, customization |

## Credits

Built on [ultrafeeder](https://github.com/sdr-enthusiasts/docker-adsb-ultrafeeder), [tar1090](https://github.com/wiedehopf/tar1090), and the excellent Docker images from [sdr-enthusiasts](https://github.com/sdr-enthusiasts).

## License

MIT — see [LICENSE](LICENSE).

## Support

[GitHub Issues](https://github.com/datboip/easyadsb/issues) · [Discussions](https://github.com/datboip/easyadsb/discussions)

---

**Made by [datboip](https://github.com/datboip)**
