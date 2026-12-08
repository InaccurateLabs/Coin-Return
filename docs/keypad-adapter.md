# Keypad adapter board

**Status: v1 schematic and placed (unrouted) PCB, not ordered.** Every keypad pinout on it comes
from philtel.org and still has to be checked on the Protel 7000 with a meter (see
[What to measure](#what-to-measure)). KiCad project:
[`PayPhone/Keypad_adapter_v1/`](../Keypad_adapter_v1/) (schematic PDF in the same folder).

## Why

A smart payphone's controller (the Protel 7000's chassis, for example) handles the keypad, the
hookswitch, the handset and the ringer as well as the coins. To let the coin board run the coins
([protel-7000.md](protel-7000.md)), the controller comes out, and something else has to be the
telephone. Instead of designing that telephone circuit, this board uses an off-the-shelf one:

```
 Protel keypad (DB-25) --+                                  coin switches + coin relay
                         +-- [keypad adapter] --- 2110V --- tip/ring --- Analog Redial line
 Bell coinless keypad ---+        |                 board                       |
   (8-pin)                     buzzer           (handset,                  coin board (I2C)
                                                 hookswitch)
```

- **2110V coinless phone board** (G-Tel 90-02103-00, $28.95; "Limited availability, product is in
  End of Life", 14 in stock 2026-12-07: buy two). A complete line-powered telephone: speech
  circuit, touch-tone dialler, ringer output. 3.75 x 3.75 in. Connections: a **7-pin keypad
  connector**, a 2-wire hookswitch, handset screw terminals or a 4-pin modular handset jack, line
  on screw terminals or RJ11, a ringer connector, a volume connector, a 3-position handset
  microphone volume jumper. G-Tel lists it for 2110V, 2110V2 and Bell-style coinless phones;
  philtel.org runs one with a Protel keypad through a hand-wired DB-25 adapter, which this board
  replaces.
- **Line requirements (G-Tel):** 24-56 V DC, loop current 22-90 mA, loop start. Analog Redial
  gives about 34 V on-hook and about 25 mA: inside the range, near its low end for current.
- **Ringer:** G-Tel sells a matching "2110V Electronic Ringer" ($6). philtel's ringer board
  plugs into the 2110V with a 2-pin cable (DuPont on the 2110V, 2.54 mm JST on the ringer).

**Not chosen:** G-Tel's GTE/Quadrum conversion kit (PP-Kit, $189: its own keypad assembly with a
phone board and a piezo ringer). It works the same way, with a new keypad instead of the phone's
own. An earlier plan, a speech circuit and an I²C keypad scanner of our own, is parked: the 2110V
does the same for $29.

## The board (v1)

| Ref | Part | Connects |
|---|---|---|
| J1 | DB-25 female, right angle (housing over the board edge) | the Protel keypad's cable |
| J2 | 1 x 8 header, 2.54 mm | a Bell coinless keypad's 8-pin cable |
| J3 | 1 x 7 header, 2.54 mm | the 2110V's keypad connector, pin for pin (female-female DuPont cable) |
| J5 | 2 x 13 header | **every DB-25 pin** (header pin n = DB-25 pin n): jumper the hookswitch and handset wires to the 2110V from here until their pins are known, and probe |
| J4 | 1 x 2 header | from the 2110V's ringer connector |
| BZ1 | 12 mm piezo, 7.6 mm pin spacing | sounds with the 2110V's ringer output |
| J6 | JST-XH 2 | an external ringer (the 2110V ringer board, or a louder buzzer), in parallel with BZ1 |
| H1-H4 | M3 holes | mounting behind the keypad |

Board 84 x 56 mm, two layers, no phone-line copper (the line goes to the 2110V's own jack), so the
main board's PhoneLine clearances don't apply. **Plug in one keypad at a time:** J1 and J2 share
the matrix wires.

![Keypad adapter v1 placement](pics/keypad-adapter-v1-placement.png)

To do on the PCB: route it (two layers, 0.25 mm tracks are plenty: keypad contacts only), and
fix the J1/J2/J3 pin mapping and the hookswitch/handset routing once measured.

## Pinouts

The keypad is a plain switch matrix: pressing a key joins its row to its column.
ROW1 = 1 2 3, ROW2 = 4 5 6, ROW3 = 7 8 9, ROW4 = \* 0 #;
COL1 = 1 4 7 \*, COL2 = 2 5 8 0, COL3 = 3 6 9 #.

| Net | Protel DB-25 (J1) | Bell 8-pin (J2) | 2110V 7-pin (J3) |
|---|---|---|---|
| ROW1 | 3 | 7 | 1 |
| ROW2 | 2 | 2 | 2 |
| ROW3 | 14 | 3 | 3 |
| ROW4 | 15 | 5 | 4 |
| COL1 | 17 | 6 | 7 |
| COL2 | 4 | 8 | 6 |
| COL3 | 1 | 4 | 5 |
| not used | the other 18 | 1 | |
| hookswitch | **?** | | (2110V's own 2-wire input) |
| earpiece | **?** | | (2110V's handset terminals) |
| microphone | **?** | | (2110V's handset terminals) |

Sources and assumptions, all **[verify]**:
- **Protel DB-25:** philtel.org's drawing shows the seven pins at the red-stripe end of the male
  connector, without pin numbers. The numbers above take the red-stripe end as pin 1 (top row
  1-4, bottom row 14-17). philtel's two drawings disagree on which bottom pin is ROW4 (15 here,
  from the wiring drawing; the pinout drawing has it one further along, at 16 in this numbering).
- **Bell 8-pin and 2110V 7-pin:** from philtel's keypad-to-2110V jumper drawing, numbered left
  to right as drawn (viewed from the bottom). Which end is pin 1 on the real parts: not known.

## What to measure

On the Protel 7000's keypad assembly, with the cable unplugged from the chassis:

1. **Keypad:** for each key, which two DB-25 pins close (meter on continuity). Confirms the table
   above, the pin numbering and the ROW4 question.
2. **Hookswitch:** the two pins that are open with the handset down and closed with it up (the
   reed switch read open on-hook, under 0.5 ohm off-hook).
3. **Handset:** the earpiece pair and the microphone pair, and their resistance both ways round.
   A carbon-equivalent microphone suits the 2110V ("most Carbon or Dynamic handsets"); an electret
   may not.
4. **Anything else on the DB-25:** the volume button, an alarm switch.
5. **The 2110V when it arrives:** its keypad connector's pin 1, its ringer output (a voltage
   for an active buzzer, or a tone for a bare piezo), and its volume connector.

## Log

- **2026-12-07:** v1 drawn: schematic (ERC clean), PCB with footprints placed, nets assigned and
  board outline, not routed (DRC: only the DB-25 silkscreen crossing the board edge, as expected
  for a connector that overhangs it).

## Sources

- [philtel.org: Use a Protel keypad with the 2110V coinless board](https://philtel.org/2023/05/22/protel-keypad-2110v.html)
  (keypad drawings)
- [philtel.org: Installing a coinless payphone board](https://philtel.org/2022/10/13/installing-a-coinless-payphone-board.html)
  (the 2110V in a GTE-style housing, its ringer board, grounding the handset's green/TX- wire
  to the housing to stop a buzz)
- [G-Tel: 2110V printed circuit board](https://payphone.com/Armored-Phone-Circuit-Board.html)
- [G-Tel: payphone conversion kit](https://payphone.com/Pay-Phone/Payphone-Conversion-Kit.html)
