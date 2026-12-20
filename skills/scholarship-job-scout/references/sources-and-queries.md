# Curated Primary Sources & Search Queries (`scholarship-job-scout`)

Always favor **official university, national funding agency, space agency, or employer domains**. Treat third-party scholarship blogs as unverified leads only.

---

## 1. MSc & PhD Scholarships / Funded Research Portals

| Region | Portal | URL | Best For |
| :--- | :--- | :--- | :--- |
| Europe | **EURAXESS** | `https://euraxess.ec.europa.eu/jobs/search` | Paid EU PhD positions, Marie Curie (MSCA), Horizon Europe labs |
| Netherlands | **AcademicTransfer** | `https://www.academictransfer.com/en/` | Salaried PhDs (TU Delft, Twente/ITC, Utrecht, Wageningen) |
| UK / Global | **FindAPhD** | `https://www.findaphd.com/phds/earth-sciences/` | Funded CDTs, NERC/EPSRC Earth observation & geomechanics PhDs |
| Germany | **DAAD Database** | `https://www2.daad.de/deutschland/stipendium/datenbank/en/21148-scholarship-database/` | Funded MSc & PhD scholarships for international students |
| Europe | **Erasmus Mundus (EMJM)** | `https://www.eacea.ec.europa.eu/scholarships/erasmus-mundus-catalogue_en` | Fully funded joint MSc programs (GIS, EO, geoinformatics) |
| Netherlands | **ITC Twente** | `https://www.itc.nl/education/study-at-itc/scholarships-and-funding/` | Geo-information Science & Earth Observation MSc/PhD |
| Germany | **GFZ Potsdam** | `https://www.gfz.de/en/career/job-offers` | InSAR, geodesy, subsidence, tectonic & geohazards PhDs |
| Switzerland | **ETH Zurich / WSL** | `https://jobs.ethz.ch/` | Landslides, alpine slope stability, remote sensing, geomechanics |
| Netherlands | **TU Delft** | `https://www.tudelft.nl/en/about-tu-delft/working-at-tu-delft/search-jobs` | Geoscience, InSAR radar, geotechnical engineering |
| Norway | **NTNU** | `https://www.ntnu.edu/vacancies` | Rock mechanics, tunneling, offshore geotechnics, geomatics |
| Canada | **UBC** | `https://www.ubc.ca/` / departmental grad pages | Mining, rock mechanics, slope stability, geological engineering |
| USA | **Colorado School of Mines** | `https://www.mines.edu/` | Geomechanics, mining, petroleum, remote sensing |
| Australia | **Curtin / UWA** | `https://www.curtin.edu.au/` / `https://www.uwa.edu.au/` | Spatial sciences, mining geotechnics, InSAR deformation |

### Grant-Based Lab Searches (Unadvertised Funded Seats)
- **Horizon Europe / CORDIS** (`cordis.europa.eu`) — search recent InSAR, landslide, subsidence, or digital-twin mine grants; active PIs often need PhDs/MSc students.
- **ERC Grants** (`erc.europa.eu`) — newly awarded Starting/Consolidator grants hire PhD researchers immediately.
- **NSF / NSERC** — award searches for slope stability, SAR interferometry, and rock mechanics.

---

## 2. GIS, Earth Observation, InSAR & Geomechanics Employers

| Sector | Organizations |
| :--- | :--- |
| Space & EO Agencies | **ESA** (`jobs.esa.int`), **EUMETSAT** (`eumetsat.int/careers`), **Copernicus** |
| Humanitarian / UN | **ReliefWeb** (`reliefweb.int/jobs` — filter GIS / Remote Sensing) |
| Geomechanics & Mining | **SRK Consulting**, **Itasca**, **Rocscience**, **Bentley / Seequent**, **Fugro**, **Worley** |
| Geospatial & SAR Tech | **ICEYE**, **Planet**, **Maxar**, **Esri**, **Trimble** |
| Cross-Sector Boards | **EarthWorks-Jobs** (`earthworks-jobs.com`), **jobs.ac.uk** |

---

## 3. Ready-to-Run `search_web` Query Templates

Replace `<YEAR>` with the current or next intake year (e.g. `2027`).

### Funded PhD / MSc Openings
```
site:euraxess.ec.europa.eu ("InSAR" OR "Sentinel-1" OR "slope stability" OR "geomechanics") PhD <YEAR>
site:academictransfer.com ("remote sensing" OR "geodesy" OR "geotechnical" OR "GIS") PhD <YEAR>
site:findaphd.com ("InSAR" OR "Google Earth Engine" OR "landslide" OR "geomechanics") funded <YEAR>
("Erasmus Mundus" OR "EMJM") ("geoinformatics" OR "earth observation" OR "remote sensing" OR "GIS") <YEAR>
site:gfz.de OR site:jobs.ethz.ch OR site:tudelft.nl ("InSAR" OR "SAR" OR "slope" OR "subsidence") PhD
```

### Industry Jobs
```
site:earthworks-jobs.com ("InSAR" OR "remote sensing" OR "geomechanics" OR "GIS")
site:jobs.esa.int ("Earth Observation" OR "SAR" OR "geospatial" OR "remote sensing")
("SRK Consulting" OR "Itasca" OR "Rocscience" OR "Seequent") ("geomechanics" OR "geotechnical" OR "GIS") careers
("ICEYE" OR "Planet" OR "Maxar") ("SAR" OR "geospatial" OR "remote sensing" OR "Python") careers
```

---

## 4. Aggregator Spam Blocklist (Never Trust Directly)

Do **not** treat deadlines, stipends, or emails from these sites as verified:
- `opportunitiescorners.com`
- `scholarshipregion.com`
- `opportunitiesforyouth.org`
- `brightscholarship.com`
- `scholarshipsads.com`
- `afterschoolafrica.com`
- `youthopportunitieshub.com`
- `opportunitydesk.org`

If a lead appears on one of these blogs, find the **official university, agency, or employer page** first and log the official URL with `--verified-domain`.
