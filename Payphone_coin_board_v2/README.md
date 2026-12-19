# Coin board v2

v2 is v1 with fixes for what the first board showed, plus ground start for coin-line phones.
No v2 board has been built yet; [coin board v1](../Payphone_coin_board_v1/) is built and working.

- Board reference: [docs/hardware-coin-board-v2.md](../docs/hardware-coin-board-v2.md)
- Assembly and bring-up: [docs/build-coin-board-v2.md](../docs/build-coin-board-v2.md)

> ⛔ **Don't order it yet.** The schematic is finished, but the PCB still needs placing and routing
> of the ground-start detector (U6, R63-R72, C31, C32, D22, J16), J1/J6 rerouted for their new pin
> order, and J1 swapped to the right-angle footprint (Update PCB from Schematic). The fab files in `jlcpcb/` are still v1's and need
> exporting again after that.

## What changes from v1

- **Cable pin order (J1, J6): 1 +5 V, 2 3.3 V (not connected), 3 SDA, 4 SCL, 5 GND**, the same as
  Analog Redial v6.1 (the boards being made now) and v7's J11, so those take a straight cable. J1 is
  the right-angle S5B-XH-A, as on v6.1. The first five v6 boards (1 GND ... 5 +5 V) need a reversed
  cable. Always check that +5 V meets +5 V before plugging in.
- **Its own 3.3 V regulator** (U5, XC6206P332MR, with C29/C30). On v1 the logic runs from the
  main board's 3.3 V over the cable, and a bad crimp or a clone ESP32 module's small regulator
  left it low. VIO now always comes from U5, fed from +5 V after F1; the host's 3.3 V pin isn't
  connected.
- **Ground start:** relay K2 (driven by Q7 from U1's P7, flyback diode D20, LED D21) grounds Tip.
  A Ring detector (R63-R66 divider, U6 LM393 with hysteresis R67-R69, LED D22) pulls RING_DET
  low while Ring is grounded, and the same divider feeds U4's AIN3. J15 is the terminal block:
  1 Tip, 2 GND, 3 Ring. Background: [ground-start.md](../docs/ground-start.md). **No firmware for
  ground start yet.**
- **J16 picks U1's P0:** shunt on 1-2 = coin 4, 2-3 = RING_DET. R72 holds P0 high with no shunt.
- **The storage capacitor** is two 120 µF / 200 V parts (C1 and C9) instead of one 220 µF.
- **JLCPCB places every surface-mount part** (U3, D3, F1, C5/C7/C14 and C29/C30 now have LCSC
  numbers). Only through-hole parts are fitted by hand.
- J13 (spare analog input), JP1 and C20 are removed. J12 is a 5.00 mm screw terminal.
- **Phone-line net class:** J15's Tip and Ring (and the divider's midpoint, RING_MID) keep 0.8 mm
  from other copper.
- Still open: J3's footprint is the same as v1's, so the v1 errata (fit the header turned 180°
  from its outline) still applies.

## Files

| File | What it is |
|---|---|
| `Payphone_coin_board_v2.kicad_pro` / `.kicad_sch` / `.kicad_pcb` | the KiCad project |
| `jlcpcb/` | fab files (still v1's until they are exported again) |
| `Payphone_coin_board_v1_schematic.pdf` | **v1's** schematic, for comparison; there is no v2 PDF yet |
| `HV_Relay.kicad_sch` | an unused leftover sheet |
