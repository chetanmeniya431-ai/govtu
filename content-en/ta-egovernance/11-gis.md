---
title_en: Geographic Information System (GIS) and Applications
---

## What is it?
- **GIS (Geographic Information System)** = **map + database** — information joined to each place on the map. Click on a village → population, schools, wells are all seen.
- **Layers** like transparent sheets: roads on one, rivers on another, villages on a third — put them one over another → the full picture.

## Rules
### 1. The 5 parts of GIS
**Hardware · Software · Data · People · Methods**.

### 2. Two kinds of data (important)

| | **Vector** | **Raster** |
|---|---|---|
| Made of | **Point, Line, Polygon** | **Cells (Pixel / Grid)** |
| Example | Well (point), road (line), field (polygon) | **Satellite photo**, height (DEM), temperature |
| When enlarged | Stays **clear** | **Breaks up** |
| Size | Small | Large |
| File | Shapefile (.shp), GeoJSON, KML | GeoTIFF |

- Each place has **Spatial data** (where — latitude, longitude) + **Attribute data** (what — name, population).
- **Coordinate system:** **WGS 84** (used by GPS). **Projection** = putting the round earth on flat paper.

### 3. Analysis

| | What | Example |
|---|---|---|
| **Overlay** | Layers **one over another** | Flood area ∩ schools |
| **Buffer** | A **distance** all around | Houses within 500 metres of a road |
| **Network analysis** | **Shortest road** | Ambulance |
| **Proximity** | What is **nearest**? | Nearest hospital |
| **DEM / Slope** | Height, slope | Where water will flow |

- **Scale:** 1 : 50,000 = 1 cm on the map = really 500 m.
- **Geofencing** = an **invisible fence** on the map; a message on going in or out (garbage vehicle, ambulance, attendance).

### 4. GIS, GPS, Remote Sensing — the difference

| | What it does |
|---|---|
| **GPS / GNSS** | **"Where am I?"** — place from satellites |
| **Remote Sensing** | **Photo from far** — satellite/drone |
| **GIS** | **Joins everything and understands it** |

- GNSS: GPS (US), GLONASS (Russia), Galileo (EU), BeiDou (China), **NavIC (India)**. NavIC: India + 1,500 km. With **NVS-03** (30 Oct 2026) **4 satellites** are working → service is full again.

### 5. Software
**QGIS** (free), **ArcGIS** (Esri), GRASS; database **PostGIS**; map server GeoServer; web Leaflet, OpenLayers. Standard **OGC: WMS (picture), WFS (data)**.

### 6. India and Gujarat (important)

| Point | Details |
|---|---|
| **BISAG-N (Gandhinagar)** | Bhaskaracharya National Institute for Space Applications and Geo-informatics; **MeitY**; made the GIS of GatiShakti |
| **PM GatiShakti** (**13 Oct 2021**) | **Shared map planning** of 44+ ministries — 1,400+ layers |
| **Bhuvan** (2009) | **ISRO**'s "Google Earth" |
| **National Geospatial Policy 2022** | Open data, target up to 2035 |
| **SVAMITVA** | Village homes by drone |
| **ULPIN (Bhu-Aadhaar)** | **14-digit** number of a piece of land |
| **DIGIPIN** (27 May 2025) | India Post; a **10-character** digital address (~4 × 4 m) |
| **Survey of India (1767)** | The oldest mapping body, Dehradun |

### 7. Uses
City planning · **disasters** (floods, path of a cyclone) · farming (crop estimates) · land records · police (**Crime mapping**) · health (where a disease spreads) · forests (lion count, fire) · tax (unregistered property).

## Tricks
- **Vector = "V-line" (lines); Raster = "square cells" (photo).**
- **GPS = where?, RS = photo, GIS = understanding.**
- **ULPIN 14, ABHA 14, DIGIPIN 10.**
- BISAG-**N** = **N**ational, **Gandhinagar** — a favourite question in Gujarat.

## Examples
**Example 1:** 4 cm on a 1 : 50,000 map. Really? → 4 × 500 m = **2 km**

**Example 2:** A village map of 1 : 4,000, 5 cm? → 5 × 40 = **200 m**

**Example 3:** Find villages within 1 km of a river. Which analysis? → **Buffer** + Overlay

**Example 4:** The boundary of a field is in which type? → **Vector — Polygon**
