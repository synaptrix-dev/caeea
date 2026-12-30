# Milestone 02 Knowledge-Base Reconciliation

## Repaired references

- `docs/README.md` now points to `docs/Knowledge_Base/` and remains locally resolvable.
- Knowledge-base generated pages use relative links within `docs/Knowledge_Base/`.
- Added `DOCUMENT_INDEX_RECONCILED.md` as the concise live index.
- Added a legacy notice to `DOCUMENT_INDEX.md` because it contained repeated sections and stale project-source claims.
- Markdown link audit found no broken relative Markdown/PDF/PNG targets in the live knowledge base.

## Known stale or unresolved references

- `DOCUMENT_INDEX.md` retained a `../../platformio.ini` reference and source rows for files not present in the live tree; those claims are now marked historical rather than live.
- Review documents refer to `include/`, `src/`, `test/` and `platformio*.ini` artifacts that are absent from the live repository.
- The exact NodeMCU/LoLin V3 PCB revision and module family remain C5.
- The legacy NodeMCU V1.0 schematic is C2 only for an exact matching board, not the user's LoLin V3.
- No ESP8266EX errata sheet was found.
- Pinout images retain unverified publisher authority and board match.

## Not changed

- C1–C5 wording and evidence scope records were preserved.
- Original historical review documents were not rewritten or treated as current source.
- No source, hardware, PDF or schematic content was replaced.
