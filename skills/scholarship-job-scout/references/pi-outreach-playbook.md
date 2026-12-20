# PI / Professor Discovery & Cold Outreach Playbook (`scholarship-job-scout`)

Most funded MSc and PhD seats are filled **before** appearing on public scholarship blogs. Finding active Principal Investigators (PIs) publishing in your exact niche is the highest-leverage channel.

---

## 1. Finding Active Funded PIs (Read-Only Research)

1. Search recent papers (last 2–3 years) matching your core technical niche:
   - `"SBAS InSAR" OR "PS-InSAR" slope stability OR mining subsidence 2025..2026`
   - `"Google Earth Engine" landslide OR deformation monitoring 2025..2026`
   - `"3D slope stability" OR "geomechanics" numerical modeling 2025..2026`
2. Check the **corresponding author's official university/institute page** (never guess email formats). Verify:
   - Official institutional email address.
   - Whether they currently supervise MSc/PhD students or list active grants (Horizon Europe, ERC, DFG, NWO, NSF, NSERC).
   - Their latest 1–2 papers so your email references real, specific work.
3. Log the verified opportunity/PI target in `opp-tracker`:
   ```sh
   $OT add --title "PhD Inquiry — <Lab Topic>" --org "<University / Institute>" \
     --kind phd --url "<official-faculty-url>" --region "<Country>" \
     --funding unknown --international yes \
     --pi-name "Prof. <Name>" --pi-email "<verified-email>" \
     --tags "InSAR,Sentinel-1,slope stability,GEE" --verified-domain --json
   ```

---

## 2. Writing the Outreach Brief (Handoff to `@mailbot`)

Export a structured handoff payload:
```sh
$OT export-handoff <ID> --json
```
Pass it to `@mailbot` (via `bot(action="handoff", from_handle="jobbot", handle="mailbot", ...)`). `@mailbot` follows `gmail-outreach-triage`:

- **Subject:** Specific & scannable, e.g. `Prospective PhD Inquiry — InSAR Slope Stability | Peter Aryee`
- **Paragraph 1 (1–2 lines):** Clear ask + specific reference to their recent paper or active project.
- **Paragraph 2 (2–3 lines):** Concrete proof of match (tools, methods, shipped project outcomes — **never expose private source code** like Aerynel's codebase).
- **Paragraph 3 (1 line):** Low-friction next step (asking if funded openings exist for the upcoming intake or whether a brief call/CV review is welcome).
- **Safety:** Always draft-only (`gmail(action="draft")`). Verify recipient address is not the owner's email. Queue approval before sending. Run `ai-humanizer` only if the user explicitly asks to humanize.

---

## 3. Pairing With `office-docs` for Application Materials

When an opportunity moves to `shortlisted`:
1. Use `office-docs` to tailor a 1–2 page CV (`.docx` / `.pdf`) emphasizing the exact `matched_keywords` returned by `opp-tracker`.
2. For formal applications, build a concise checklist in the tracker notes (`opp-tracker status <id> shortlisted --notes "..."`):
   - Transcripts & degree certificate
   - Tailored CV + Motivation Letter / Research Statement
   - 2–3 academic/professional referees
   - English proficiency proof (if required by the official page)
   - Official portal deadline & timezone
3. Mark status progression honestly: `found → shortlisted → emailed → applied → interview → offer` (or `rejected` / `expired`).
