# Coin board v3

> ⚠️ **Not finished, do not use.** This is [v2](../Payphone_coin_board_v2/) with C1 and C9
> swapped to a bigger-diameter, shorter capacitor. The parts are not yet re-placed or re-routed,
> there are no fab files, and nothing has been built.

## What changes from v2

- **C1 and C9:** Chemi-Con **EKXJ201ELL121ML20S** (120 µF, 200 V, 16 mm can, 7.5 mm lead spacing,
  21.5 mm seated height) instead of v2's EKXJ201ELL121MJ40S (10 mm, about 41.5 mm tall). The
  footprint is `Capacitor_THT:CP_Radial_D16.0mm_P7.50mm`, with the part number in the schematic's
  `MPN` field. The two cans need about 17 mm between centres.
- **To do:** place and route C1 and C9 (they still sit at v2's positions, so DRC reports
  courtyard overlaps and HV clearance errors there), then re-run DRC and the schematic parity check.

## Other open items carried over from v2

- J1/J6 pin order: go back to v1's order (1 GND ... 5 +5 V), keeping the footprint rotation, so a
  reversed (pin 1 to pin 5) cable lies flat with no twist; see
  [v2's README](../Payphone_coin_board_v2/README.md).
- J1 part: the BOM lists the Adam Tech 25SH-B-05-TR, not yet checked against the footprint.
- J3's footprint errata from v1 still applies.
