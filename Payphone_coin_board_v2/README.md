# Coin board v2 (in progress: do not use)

> ⛔ **Not finished. Don't order or build this board.** The schematic has the new parts, but the
> PCB isn't routed for them and nothing here has been built or tested. The files in `jlcpcb/`
> are left over from v1 (their BOM and placement files still say v1): **don't send them to a
> fab.** Build [coin board v1](../Payphone_coin_board_v1/) instead.

v2 is v1 with fixes for what the first board showed, plus ground start for coin-line phones.

## What changes from v1

- **Its own 3.3 V regulator** (U5, XC6206P332MR, with C29/C30). On v1 the logic runs from the
  main board's 3.3 V over the cable, and a bad crimp or a clone ESP32 module's small regulator
  left it low, which upset the voltage readings and reset the I/O expander. A 3-pin header
  (JP2, "VIO source") picks the on-board regulator or the cable's 3.3 V; it replaces v1's
  solder jumper JP1.
- **Ground start** for coin-first coin-line phones, which wait for the line to ground a lead
  before they give dial tone: relay K2 (G6S-2 type, 5 V), driven by Q7 (MMBT3904) from the
  expander's P7, with a flyback diode (D20), a green LED (D21) that lights while it's on, and
  a 3-pin connector J15. Background and wiring: [ground-start.md](../docs/ground-start.md).
  **No firmware for it yet.**
- **The storage capacitor** is two 120 µF / 200 V parts (C1 and C9) instead of one 220 µF.
- The connector part numbers are written out in full (Molex 0026604030 / 0026604040), J10 is
  labelled "2-coil Enable", and J12 has no value.

## Files

| File | What it is |
|---|---|
| `Payphone_coin_board_v2.kicad_pro` / `.kicad_sch` / `.kicad_pcb` | the KiCad project (PCB not routed for the new parts) |
| `Payphone_coin_board_v1_schematic.pdf` | **v1's** schematic, for comparison; there is no v2 PDF yet |
| `Coin board bracket/` | the 3D-printed mounting bracket (STL and 3MF); it fits v1 |
| `jlcpcb/` | v1's fab files, not v2's: don't use |
| `HV_Relay.kicad_sch` | an unused leftover sheet |
