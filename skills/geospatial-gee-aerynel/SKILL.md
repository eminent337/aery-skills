---
name: geospatial-gee-aerynel
description: Use when running Google Earth Engine (GEE) analysis, Sentinel-1/2 or DEM workflows, InSAR/geomechanics solvers, or controlling Aerynel Desktop's local MCP bridge (http://127.0.0.1:47821).
---

# Geospatial, Google Earth Engine & Aerynel Playbook (`geospatial-gee-aerynel`)

Practical operating guide for remote sensing, Google Earth Engine (JS & Python), and live **Aerynel Desktop** geomechanics workflows (used by both Aery and `@geobot`).

## 1. Aerynel Desktop Local MCP Bridge (`127.0.0.1:47821`)
Always check health first before sending solver payloads:

```sh
curl -s http://127.0.0.1:47821/health
```

Available HTTP routes in Aerynel Desktop (`mcp_bridge.rs`):
- **Health & state:** `GET /health`, `GET /state`, `GET /docs?q=<term>`, `POST /sync_state`
- **Numerical solvers:**
  - `POST /solve_ssr` — 3D slope stability Strength Reduction Method
  - `POST /run_mpm_runout` — MPM landslide runout simulation
  - `POST /back_analyze` — InSAR-constrained back-analysis
  - `POST /add_surcharge`, `POST /clear_surcharges` — bench/haul-truck surcharge loads
- **Itasca `.dat` workflows:** `POST /validate_dat`, `POST /run_dat`, `POST /export_itasca`

**Safety rules:**
- Never expose or leak Aerynel source code in public posts/outputs (Aerynel stays closed-source).
- Never print OAuth tokens, refresh tokens, or client secrets from `~/.config/earthengine/credentials`.

## 2. Google Earth Engine Recipes (JS & Python)

### Core Datasets
- **Sentinel-2 SR (10m optical):** `COPERNICUS/S2_SR_HARMONIZED` (filter `CLOUDY_PIXEL_PERCENTAGE < 20`, mask `QA60` bits 10 & 11 or `SCL`).
- **Dynamic World LULC (10m near-real-time):** `GOOGLE/DYNAMICWORLD/V1` (`label` band, classes 0–8).
- **Sentinel-1 SAR (10m all-weather):** `COPERNICUS/S1_GRD` (`instrumentMode == 'IW'`, `VV`/`VH`).
- **Copernicus 30m DEM:** `COPERNICUS/DEM/GLO30` (select `DEM`).

### Core Analysis Guardrails
- Always clip/filter collections by `roi` AND date range **before** calling `.median()`, `.reduceRegion()`, or `.evaluate()`.
- Always pass `scale`, `bestEffort: true`, and `maxPixels: 1e13` on regional reductions or Drive exports.
- Avoid `.getInfo()` inside loops — compute server-side with `.map()` and call `.evaluate()` / `.getInfo()` once on the reduced result.
- In Aerynel Desktop, Earth Engine sessions use persistent refresh-token auto-renewal (look for the **Auto** badge in the account strip).

## 3. CRS & Raster Hygiene
- Verify CRS explicitly before area, distance, slope, or volume math: **never compute meters/areas in `EPSG:4326`**. Reproject to the local UTM zone (e.g., `EPSG:32630` for Ghana / Tarkwa).
- Report explicit units (`m`, `m²`, `ha`, `mm/yr`, `FoS`) and CRS in every deliverable.
- When running heavy Blender/ML/FFmpeg/InSAR jobs beyond local CPU/GPU capacity, load `colab-gpu-offload` and dispatch to Google Colab.

## 4. Verification Checklist
- [ ] Aerynel `/health` checked (`HTTP 200`) before bridge calls.
- [ ] CRS confirmed as projected metric system for area/slope/volume calculations.
- [ ] GEE scripts pre-filtered by ROI + dates with `bestEffort: true` / `maxPixels`.
- [ ] Deliverable paths, summary stats, and key caveats recorded cleanly (and handed off to `@socialbot` or `@mailbot` when requested).
