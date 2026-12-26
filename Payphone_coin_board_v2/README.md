[Coin Return](../README.md) · [Phones & relays](../docs/phones.md) · [v1 reference](../docs/hardware-coin-board.md) · [Build v1](../docs/build-coin-board.md) · [Assembled v1](../docs/coin-board-v1-assembled.md) · [v2 reference](../docs/hardware-coin-board-v2.md) · [Build v2](../docs/build-coin-board-v2.md) · [Firmware](../docs/payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Coin Return v2

v2 is the next version: v1 with fixes for what the first board showed, plus ground start as an option for coin-first phones. A loop-start phone doesn't use it and works as on v1. The first v2 boards were ordered from JLCPCB on 2026-12-19 and haven't been built or tested yet; [Coin Return v1](../Payphone_coin_board_v1/) is built and working, and is the one to build today.

- Board reference: [docs/hardware-coin-board-v2.md](../docs/hardware-coin-board-v2.md)
- Assembly and bring-up: [docs/build-coin-board-v2.md](../docs/build-coin-board-v2.md)

> ⚠️ **Untested.** These are the files the first order was made from. Wait for the bring-up results before ordering your own.

## What changes from v1

- **Cable pin order:** J6 (the 2.54 mm header) is **1 +5 V, 2 3.3 V (not connected), 3 SDA, 4 SCL, 5 GND**, the same as [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) v6.1's and v7's J11. J1 is fitted as a **vertical** JST XH (B5B-XH-A) turned 180° on the same pads, so its pin 1 is the GND pad: **J1 is 1 GND, 2 SCL, 3 SDA, 4 3.3 V (not connected), 5 +5 V**, v1's order. A flat ribbon from J1 to a v6.1 or v7 J11 is then a **reversed** cable (pin 1 to pin 5) with no twist. Always check that +5 V meets +5 V before plugging in.
- **Its own 3.3 V regulator** (U5, XC6206P332MR, with C29/C30). On v1 the logic runs from the main board's 3.3 V over the cable, and a bad crimp or a clone ESP32 module's small regulator left it low. VIO now always comes from U5, fed from +5 V after F1; the host's 3.3 V pin isn't connected.
- **Ground start:** relay K2 (driven by Q7 from U1's P7, flyback diode D20, LED D21) grounds Tip. A Ring detector (R63-R66 divider, U6 LM393 with hysteresis R67-R69, LED D22) pulls RING_DET low while Ring is grounded, and the same divider feeds U4's AIN3. J15 is the terminal block: 1 Tip, 2 GND, 3 Ring. Background: [ground-start.md](../docs/ground-start.md). **No firmware for ground start yet.**
- **J16 picks U1's P0:** shunt on 1-2 = coin 4, 2-3 = RING_DET. R72 holds P0 high with no shunt.
- **The storage capacitor** is two 120 µF / 200 V parts (C1 and C9) instead of one 220 µF.
- **JLCPCB places every surface-mount part** (U3, D3, F1, C5/C7/C14 and C29/C30 now have LCSC numbers), and solders the 2-pin headers (J7-J10, J14) and both relays (K1, K2). The other connectors, C1, C9 and U4 are fitted by hand.
- J13 (spare analog input), JP1 and C20 are removed. J12 is a 5.00 mm screw terminal.
- **Phone-line net class:** J15's Tip and Ring (and the divider's midpoint, RING_MID) keep 0.8 mm from other copper.
- **Still open, for v3: a shorter, fatter C1/C9.** Use the Chemi-Con EKXJ201ELL121ML20S (120 µF, 200 V, 16 mm can, 7.5 mm lead spacing, 21.5 mm seated height, $2.51 each at Digikey, 972 in stock on 2026-12-22) instead of v2's 10 mm, 41.5 mm EKXJ201ELL121MJ40S. It doesn't fit v2's layout (checked 2026-12-22, same size as the Chinsan VQ2E121MPI1620E): v2's C1 and C9 are 10 mm cans on 5 mm pitch with centres about 10.8 mm apart, and two 16 mm cans need about 17 mm and would hit Rfbt1, R59 and the board edge. On v3, use the `CP_Radial_D16.0mm_P7.50mm` footprint, re-space C1 and C9, and move the neighbours. Update the BOM and the docs' "about 41 mm" notes.
- Still open: J3's footprint is the same as v1's, so the v1 errata (fit the header turned 180° from its outline) still applies.
- **J1 on the ordered boards:** the copper and the silkscreen are the right-angle S5B-XH-A's. The fitted part is a vertical B5B-XH-A turned 180° (2026-12-23), so the board's square pad 1 (the +5 V end) takes the connector's pin 5, and the connector's pin 1 goes on the GND pad. The KiCad files show it that way (footprint rotated, J1's pins renumbered, same copper). Why: with the boards facing each other, a flat ribbon joins the right side of one connector to the left side of the other, and GND was on the right of both, so a pin 1 to pin 1 cable needed a half twist. Checked against the footprints and rotations on 2026-12-22. The v2 fab files in `jlcpcb/` are still the ones ordered. J6 keeps its +5 V on pin 1, so J1 and J6 are numbered opposite ways: use one.

## Files

| File | What it is |
|---|---|
| `Payphone_coin_board_v2.kicad_pro` / `.kicad_sch` / `.kicad_pcb` | the KiCad project |
| `jlcpcb/` | fab files: gerbers, and the BOM and placement files in `production_files/` |
| `Payphone_coin_board_v1_schematic.pdf` | **v1's** schematic, for comparison; there is no v2 PDF yet |
| `HV_Relay.kicad_sch` | an unused leftover sheet |
