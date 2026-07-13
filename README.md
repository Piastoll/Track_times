# Track Day Lap Times — Art & Niko

An interactive visualization of lap times from a track day, with two drivers
(**Art** and **Niko**) swapping between two cars (**MX-5** and **Focus RS**).

**Live page:** _once deployed, this will be at_ `https://<your-username>.github.io/<repo-name>/`

## What it shows

- **Lap time over the session** — a line chart, one point per recorded lap.
- **Group / colour by** — Driver & Car (4 series), just Driver, or just Car.
- **Filters** — toggle drivers and cars on/off.
- **Stat tiles** — fastest lap overall, plus best lap per driver and per car
  (these update with the filters).

Missing laps (only one car had a camera, so some times weren't recorded) are
simply left out, leaving gaps in the lines.

## The data

Everything comes from `Czasy.xlsx`. The parsed, clean records live in
[`data.json`](data.json) — one object per recorded lap:

```json
{ "lap": 4, "driver": "Art", "car": "Focus RS", "time": 47.17 }
```

`time` is the lap time in seconds. Car assignment follows the "Car switch"
column: by default Art drives the **MX-5** and Niko the **Focus RS**; on laps
marked `yes` they swap.

### Regenerating `data.json`

If you update the spreadsheet, regenerate the data file with
[`build_data.py`](build_data.py) (needs Python + `openpyxl`):

```bash
pip install openpyxl
python build_data.py            # reads ../Czasy.xlsx by default
python build_data.py path/to/Czasy.xlsx
```

## Deploy to GitHub Pages

1. Create a new GitHub repository and push **the contents of this folder** to it
   (this folder is the repo root — `index.html` must be at the top level).
2. On GitHub: **Settings → Pages → Build and deployment**.
3. Set **Source** to *Deploy from a branch*, branch `main`, folder `/ (root)`,
   then **Save**.
4. Wait a minute; your page appears at
   `https://<your-username>.github.io/<repo-name>/`.

> ⚠️ Do **not** put the large `.mp4` video files in this repo — GitHub rejects
> files over 100 MB and Pages has size limits. The included `.gitignore` already
> excludes video files.

## Running locally

The page loads `data.json` with `fetch()`, which browsers block when you open
the file directly (`file://`). Serve it over HTTP instead:

```bash
python -m http.server 8000
# then open http://localhost:8000
```

## Files

| File | Purpose |
|------|---------|
| `index.html` | The visualization (self-contained; loads Chart.js from a CDN) |
| `data.json` | Clean lap records parsed from the spreadsheet |
| `build_data.py` | Regenerates `data.json` from `Czasy.xlsx` |
| `.gitignore` | Keeps video files and clutter out of the repo |
