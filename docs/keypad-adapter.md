# Keypad adapter board

**Status: v1 is routed and ordered (JLCPCB files in the KiCad folder); not built or tested yet.** The Protel connector's handset, hookswitch and V1 pins are read from its labels; the keypad pins come from philtel.org and still have to be checked on the Protel 7000 with a meter (see [What to measure](#what-to-measure)). KiCad project: [`Keypad_adapter_v1/`](../Keypad_adapter_v1/) (schematic PDF in the same folder).

## Why

A smart payphone's controller (the Protel 7000's chassis, for example) handles the keypad, the hookswitch, the handset and the ringer as well as the coins. To let the Coin Return board run the coins ([protel-7000.md](protel-7000.md)), the controller comes out, and something else has to be the telephone. Instead of designing that telephone circuit, this board uses an off-the-shelf one:

```
 Protel keypad (DB-25) --+                                  coin switches + coin relay
                         +-- [keypad adapter] --- 2110V --- tip/ring --- Analog Redial line
 Bell coinless keypad ---+        |                 board                       |
   (8-pin)                     buzzer           (handset,                  Coin Return board (I2C)
                                                 hookswitch)
```

- **2110V coinless phone board** ([2110V.md](2110V.md): what's on it, its connectors and settings; G-Tel 90-02103-00, $28.95; "Limited availability, product is in End of Life", 14 in stock 2026-12-07: buy two). A complete line-powered telephone: speech circuit, touch-tone dialler, ringer output. 3.75 x 3.75 in. Connections: a **7-pin keypad connector**, a 2-wire hookswitch, handset screw terminals or a 4-pin modular handset jack, line on screw terminals or RJ11, a ringer connector, a volume connector, a 3-position handset microphone volume jumper. G-Tel lists it for 2110V, 2110V2 and Bell-style coinless phones; philtel.org runs one with a Protel keypad through a hand-wired DB-25 adapter, which this board replaces.
- **Line requirements (G-Tel):** 24-56 V DC, loop current 22-90 mA, loop start. [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) gives about 34 V on-hook and about 25 mA: inside the range, near its low end for current.
- **Ringer:** G-Tel sells a matching "2110V Electronic Ringer" ($6). philtel's ringer board plugs into the 2110V with a 2-pin cable (DuPont on the 2110V, 2.54 mm JST on the ringer).

**Not chosen:** G-Tel's GTE/Quadrum conversion kit (PP-Kit, $189: its own keypad assembly with a phone board and a piezo ringer). It works the same way, with a new keypad instead of the phone's own. An earlier plan, a speech circuit and an I²C keypad scanner of our own, is parked: the 2110V does the same for $29.

## The board (v1)

| Ref | Part | Connects |
|---|---|---|
| J1 | DB-25 female, right angle (housing over the board edge) | the Protel keypad's cable |
| J2 | 1 x 8 header, 2.54 mm | a Bell coinless keypad's 8-pin cable |
| J3 | 1 x 7 header, 2.54 mm | the 2110V's keypad connector, pin for pin (female-female DuPont cable) |
| J5 | 2 x 13 header | **every DB-25 pin** (header pin n = DB-25 pin n): for probing, and for V1 (pin 5) until its use is known |
| J7 | 1 x 2 header | the 2110V's 2-wire hookswitch input: H1, H2 |
| J8 | 1 x 4 header | the 2110V's handset terminals: 1 R1 yellow, 2 R2 black (receiver), 3 T1 red, 4 T2 green (transmitter) |
| J4 | 1 x 2 header | from the 2110V's ringer connector |
| BZ1 | TDK PS1240P02BT, 12 mm piezo, 7.6 mm pin spacing | sounds with the 2110V's ringer output |
| J6 | JST-XH 2 | an external ringer (the 2110V ringer board, or a louder buzzer), in parallel with BZ1 |
| C1 | 1 µF, 250 V DC polyester film capacitor, 15 mm pitch | **optional, for a mechanical bell:** in series with the bell coil, between J9's Tip and the coil, so the coil only sees the ringing and doesn't draw loop current ([protel-7000.md §9](protel-7000.md)) |
| J9 | 4-position screw terminal, 5.00 mm | **optional, for a mechanical bell:** 1 Tip and 2 Ring from the line (in parallel with the 2110V's line terminals), 3 and 4 the bell coil |
| H1-H4 | M3 holes | mounting behind the keypad |

Board 84 x 56 mm, two layers. The line itself goes to the 2110V's own terminals; the only phone-line copper here is the optional bell circuit, J9 and C1 (nets LINE_TIP, LINE_RING, BELL_COIL), which carries the ringing: up to about 90 V RMS on a real line, about 60 V RMS from Analog Redial. Those nets are in the PhoneLine net class (0.8 mm clearance, 0.4 mm tracks). Without a bell, leave J9 and C1 off. **Plug in one keypad at a time:** J1 and J2 share the matrix wires.

**Wiring a mechanical bell:** run two wires from the line (the 2110V's tip and ring terminals) to J9 1 (Tip) and 2 (Ring), and the bell coil's two wires to J9 3 and 4. The circuit is then Tip, C1, the coil, Ring: the capacitor passes the 20-30 Hz ringing and blocks the DC loop current, so the bell only rings and doesn't hold the line. The capacitor must be non-polarised and rated 250 V or more.

**v1's silkscreen reads "0.47uF" on C1, but fit 1 µF** (the schematic value text was never changed before the order). For v2, change the value text to 1uF, or leave the value off the silkscreen.

**C1's value:** 0.47 µF is the traditional value (a Western Electric 500's network uses about 0.45 µF), sized for a phone company line's 75-90 V ringing. Analog Redial rings at about 60 V, so the board uses **1 µF**: the capacitor sets most of the ringing current, and 1 µF passes about twice what 0.47 µF does, so the bell is noticeably louder. If the bell is still quiet, set the ring frequency first (Settings → Diagnostics → Ring frequency test), then try **2.2 µF**. A bigger capacitor doesn't harm the bell, but it loads the line's ring generator more, so don't go bigger than you need. All three values come in 250 V film with 15 mm lead spacing, which fits C1's footprint.

## BOM (DigiKey, prices 2026-12)

| Ref | Qty | Part | Mfr P/N | DigiKey P/N | Unit price | In stock | Notes |
|---|---|---|---|---|---|---|---|
| J1 | 1 | DB-25 female receptacle, right angle, THT, board locks | Assmann WSW **A-DF 25 A/KG-T4S** | **[AE10937-ND](https://www.digikey.com/en/products/detail/assmann-wsw-components/A-DF-25-A-KG-T4S/1241818)** | $1.66 | 1,111 | fits the board's DSUB-25 Socket Horizontal footprint (same 2.77 x 2.84 mm pins and board-lock holes); alt: Amphenol ICC D25S13A4GV00LF ([609-1507-ND](https://www.digikey.com/en/products/result?keywords=609-1507-ND), $3.67) |
| J2-J5, J7, J8 | | various 2.54 mm pin headers | | | | | 1x8, 1x7, 2x 1x2, 1x4 and 2x13, vertical (or cut from break-away strips) |
| J6 | 1 | JST-XH 2-pin header, vertical | JST B2B-XH-A | [455-B2B-XH-A-ND](https://www.digikey.com/en/products/result?keywords=455-B2B-XH-A-ND) | $0.10 | 168,695 | external ringer plug |
| BZ1 | 1 | piezo transducer, 12 mm, externally driven | TDK **PS1240P02BT** | **[445-2525-1-ND](https://www.digikey.com/en/products/result?keywords=445-2525-1-ND)** (CT) | $0.77 | 42,191 | 4 kHz, 12.2 mm dia, 0-30 V drive; alt: Murata PKM13EPYH4000-A0 ([490-4698-1-ND](https://www.digikey.com/en/products/result?keywords=490-4698-1-ND)), Mallory PT-2040PQ 22 mm/90 dB ([458-1078-ND](https://www.digikey.com/en/products/result?keywords=458-1078-ND), $1.70) if a bigger footprint is wanted |
| C1 | 1 | film capacitor 1 µF ±10%, 250 V DC (160 V AC), metallized polyester, radial THT, 15 mm pitch, 18.5 x 8 mm | Cornell Dubilier **105MMR250K** | **[1572-1190-ND](https://www.digikey.com/en/products/detail/cornell-dubilier-knowles/105MMR250K/5410542)** | $0.77 | 2,605 | **optional, for a mechanical bell;** 0.47 µF (traditional) or 2.2 µF (louder) also fit, see C1's value above |
| J9 | 1 | screw terminal, 4 positions, 5.00 mm, side wire entry, THT, 300 V, 12-30 AWG | Würth **691137710004** | **[732-10957-ND](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/691137710004/6644053)** | $0.73 | 3,642 | **optional, for a mechanical bell;** 5.00 mm pitch, not 5.08 mm: the footprint must match |
| H1-H4 | 4 | M3 mounting hole | - | - | - | - | |

Total: about **$2.55** at unit quantities, plus the pin headers (about $1) and the PCB; the optional bell parts (C1, J9) add about $1.50.

**On the buzzer:** DigiKey doesn't carry a drop-in "phone electronic ringer" module — the real 2110V ringer is G-Tel's $6 piezo board (plugs into J6). The on-board alternative is any 12 mm externally-driven piezo transducer for BZ1; the 2110V's ringer output drives it, and its output type (DC pulse vs tone) still has to be measured — that's why the docs say **[verify]** for active vs passive. The TDK PS1240P02BT (0-30 V drive range) and the Murata PKM13E are both safe picks; for more volume, the 22 mm Mallory at 90 dB, or a real bell on C1.

![Keypad adapter v1 placement](pics/keypad-adapter-v1-placement.png)

The picture above is the routed v1 board as ordered. J9, C1 and their tracks carry the line, so they keep 0.8 mm from everything else (the PhoneLine net class); the keypad tracks are 0.25 mm and the handset and hookswitch tracks 0.4 mm, since they carry the loop current. Still to do: check the keypad pin mapping with a meter, and fix whatever the first boards show in a v2.

## Pinouts

![Protel keypad assembly DB-25 pinout](pics/protel-keypad-db25.png)

The Protel keypad assembly's DB-25 is male; the pin numbers are moulded on it. Pins 1-4 are empty, which shows philtel.org's drawing is of the connector's face: its seven keypad pins are at the other end, 10-13 and 22-25.

The keypad is a plain switch matrix: pressing a key joins its row to its column. ROW1 = 1 2 3, ROW2 = 4 5 6, ROW3 = 7 8 9, ROW4 = \* 0 #; COL1 = 1 4 7 \*, COL2 = 2 5 8 0, COL3 = 3 6 9 #.

| Net | Protel DB-25 (J1) | Bell 8-pin (J2) | 2110V (J3, J7, J8) | Source |
|---|---|---|---|---|
| ROW1 | 11 | 7 | keypad 1 | philtel **[verify]** |
| ROW2 | 12 | 2 | keypad 2 | philtel **[verify]** |
| ROW3 | 25 | 3 | keypad 3 | philtel **[verify]** |
| ROW4 | 23 | 5 | keypad 4 | confirmed 2026-12-10 |
| COL1 | 22 | 6 | keypad 7 | philtel **[verify]** |
| COL2 | 10 | 8 | keypad 6 | philtel **[verify]** |
| COL3 | 13 | 4 | keypad 5 | philtel **[verify]** |
| Transmitter T1 (red) | 7 | | handset | connector label |
| Transmitter T2 (green) | 19 | | handset | connector label |
| Receiver R1 (yellow) | 9 | | handset | connector label |
| Receiver R2 (black) | 21 | | handset | connector label |
| Hookswitch H1 | 8 | | hookswitch | connector label |
| Hookswitch H2 | 20 | | hookswitch | connector label |
| V1 | 5 | | (J5 only) | connector label; use not known, likely the volume button |
| empty | 1-4 | 1 | | |

Handset readings: red-green (transmitter) 1.4 k, black-yellow (receiver) 159 ohm, nothing between the pairs. 159 ohm is a dynamic receiver. 1.4 k is too high for a carbon or dynamic microphone: probably an amplified electret ("carbon-equivalent") that takes its power from the line. Read it both ways round: an amplified element reads differently with the meter leads swapped.

Sources and assumptions:
- **Protel DB-25 keypad pins:** philtel.org's drawing, numbered by its position on the connector. ROW4 is on pin 23 (confirmed; philtel's wiring drawing shows 24, its pinout drawing 23).
- **Bell 8-pin and 2110V 7-pin:** from philtel's keypad-to-2110V jumper drawing, numbered left to right as drawn (viewed from the bottom). Which end is pin 1 on the real parts: not known.

### 2110V board connectors

![The 2110V board's connectors and where each goes on the keypad adapter](pics/2110v-board-connectors.png)

The 2110V's own connectors ([2110V.md](2110V.md) has the details): the adapter's J3, J4, J7 and J8 plug into its keypad, ringer, hookswitch and handset connectors. Dashed ones were read from the photo and G-Tel's listing, and have not been checked with a meter.

### 2110V keypad connector (7 pins)

![2110V coinless board, 7-pin keypad connector](pics/2110v-keypad-7pin.png)

The 2110V's keypad connector takes the same seven matrix wires as the Protel and Bell keypads, in its own order: rows 1-4 on pins 1-4, then COL3, COL2, COL1 on pins 5-7. The diagram also shows which Protel DB-25 pin and which Bell 8-pin pin feeds each one; they are the J1, J2 and J3 rows of the table above. The order is philtel's: it comes from the jumper he traced between a Bell keypad and a 2110V, and has not been checked on a 2110V here. The board's photo ([2110V.md](2110V.md)) shows seven pins and two empty holes beyond the last one; which end is pin 1 is not marked in it.

### Quadrum HD500030D keypad (2 x 8)

The Quadrum payphone's keypad assembly (HD500030D) has a 16-pin, 2 x 8 connector on its board. Its cable's far end plugs into the phone's main board. Pin numbering, looking into that far-end connector with its key (the tab) at the top: **pins 1-8 along the top row, left to right; 9-16 along the bottom row, left to right.** The main board's header, looked at from the front with its key slot at the top, is the mirror image: pin 1 at the top right.

![Quadrum keypad cable, 2 x 8, looking into the cable end](pics/quadrum-keypad-2x8-cable.png)

![Quadrum main board keypad header, looking at its pins](pics/quadrum-keypad-2x8-board.png)

| Pin | Net | Measured |
|---|---|---|
| 1 | handset, red wire | |
| 2 | handset, green wire | |
| 3 | not measured yet | |
| 4 | COL1 (1 4 7 \*) | keys 1, 4, 7, \* |
| 5 | COL2 (2 5 8 0) | keys 2, 5, 8, 0 |
| 6 | COL3 (3 6 9 #) | keys 3, 6, 9, # |
| 7 | ROW1 (1 2 3) | keys 1, 2, 3 |
| 8 | ROW2 (4 5 6) | keys 4, 5, 6 |
| 9, 10 | hookswitch: closed off-hook | |
| 11, 12 | hookswitch: closed on-hook | |
| 13 | handset, yellow wire | |
| 14 | handset, black wire | |
| 15 | ROW4 (\* 0 #) | keys \*, 0, # |
| 16 | ROW3 (7 8 9) | keys 7, 8, 9 |

Every key measured: a pressed key joins its row to its column with 25-200 ohm between them (carbon pads on rubber keys), which any keypad decoder or DTMF chip reads as closed.

| Key | Pins | Key | Pins | Key | Pins |
|---|---|---|---|---|---|
| 1 | 4-7 | 2 | 5-7 | 3 | 6-7 |
| 4 | 4-8 | 5 | 5-8 | 6 | 6-8 |
| 7 | 4-16 | 8 | 5-16 | 9 | 6-16 |
| \* | 4-15 | 0 | 5-15 | # | 6-15 |

Still to measure on this keypad:
1. The handset's pairs. The colours match the Protel handset's, so red/green (1-2) is likely the microphone and yellow/black (13-14) the earpiece. Check with a meter: the earpiece reads about 150 ohm, the microphone more (the Protel handset's read 1.4 k).
2. Pin 3: anything on it (volume button, ground, shield).

## What to measure

1. **Keypad:** for each key, which two DB-25 pins close (meter on continuity). Confirms the matrix pins (ROW4 on 23 is already confirmed).
2. **Transmitter both ways round** (red-green, then green-red): a different reading means an amplified element with a polarity, so T1/T2 must go the right way round on the 2110V. philtel found the 2110V's TX- terminal is its ground: green (T2) is likely TX-.
3. **V1 (pin 5):** which pin it closes to when the volume button is pressed.
4. **The 2110V when it arrives:** its keypad connector's pin 1, its handset terminal labels, its ringer output (a voltage for an active buzzer, or a tone for a bare piezo), and its volume connector.

## v2: a standalone telephone board (planned)

Chosen 2026-12-07: our own line-powered telephone board instead of the 2110V. It works on any phone line (Analog Redial or not), needs no Analog Redial firmware, and replaces an end-of-life part with ones in production. The Coin Return board stays as it is, on I²C.

| Job | Part | Notes |
|---|---|---|
| Speech circuit | **UTC TEA1062NG-S16-R**, SOIC-16 (LCSC **C73297**, about $0.38, about 2,000 in stock; also in JLCPCB's library) | Unisonic's version of the classic Philips/NXP TEA1062: line interface, microphone and earpiece amplifiers, sidetone, line-loss compensation, DTMF input with confidence tone, mute input (**active high** on the TEA1062N; the TEA1062AN is active low). Works from 1.6 V across it; about 4 V at 15 mA. The datasheet's application circuit gives every value, so the levels come from it |
| Power for the microcontroller | the TEA1062's VCC | **1.2 mA at 2.2-2.7 V** (datasheet, 15 mA line current), only while off-hook |
| Keypad, touch tones | a low-power microcontroller running from that: **ATtiny412** class (1.8 V minimum, about 0.5 mA at 1-2 MHz, built-in DAC for the tones, UPDI programming). The CH32V003 is out: it needs 2.7 V | scans the 3 x 4 matrix, makes the two tones (DAC, filtered) into the DTMF input, holds MUTE during each tone |
| Hookswitch | the reed switch connects the circuit to the line (through a small switch rated for line voltage) | |
| Line input | bridge rectifier, TVS, PhoneLine clearances | |
| Ringer | powered by the ring voltage: capacitor, bridge, zener, piezo (or a ringer IC) | works on-hook, with nothing else powered |
| Programming | UPDI pads; later perhaps over the line (an audio bootloader, as [TinyAudioBoot](https://github.com/telavivmakers/TinyAudioBoot) does for the ATtiny85, but with slower FSK to suit a phone line) | |

Still to check: the handset's microphone. The TEA1062 takes a dynamic, magnetic or piezo microphone (symmetric input) or an electret (with bias). The Protel handset's 1.4 k reading suggests an amplified carbon-replacement element, which may need bias from VCC or a swap for a plain electret capsule.

## Our own phone circuit instead of the 2110V?

Possible, but it's most of a telephone: the 2110V does all of this for $29.

| Job | What it needs |
|---|---|
| Line input | bridge rectifier (either polarity), surge protection (TVS), PhoneLine clearances |
| Hookswitch | the reed switch drives an optoMOSFET (400 V class) that connects the circuit to the line; the reed itself shouldn't see line voltage |
| Loop current | a DC load that holds about 25 mA at a few volts |
| Handset | a speech circuit: power for the amplified transmitter, the receiver, a hybrid (transformer or transistor network) to split send and receive, and some sidetone |
| Dialling | the keypad as touch tones: a dialler chip (most keypad-input ones are obsolete), a small microcontroller making the tones, or the keys sent to Analog Redial over I²C (no tones on the line, but firmware work) |
| Ringer | a ring detector and buzzer, or Analog Redial switching a buzzer over I²C |

The audio side (levels, sidetone, hum) is where the time goes: expect several rounds of prototypes. The I²C route fits Analog Redial best (one cable with the Coin Return board, no tones to make), but it only works on an Analog Redial line. Worth doing later, once the 2110V version works and the 2110V runs out.

## Log

- **2026-12-07 (later):** the Protel connector's labels give the handset (T1 7 red, T2 19 green, R1 9 yellow, R2 21 black), hookswitch (H1 8, H2 20) and V1 (5); pins 1-4 empty, so philtel's keypad pins are 10-13 and 22-25. Handset: transmitter 1.4 k, receiver 159 ohm. Board updated: keypad pins moved, J7 (hookswitch) and J8 (handset) added; ERC clean, PCB matches the schematic.
- **2026-12-07:** v1 drawn: schematic (ERC clean), PCB with footprints placed, nets assigned and board outline, not routed (DRC: only the DB-25 silkscreen crossing the board edge, as expected for a connector that overhangs it).

## Sources

- [philtel.org: Use a Protel keypad with the 2110V coinless board](https://philtel.org/2023/05/22/protel-keypad-2110v.html) (keypad drawings)
- [philtel.org: Installing a coinless payphone board](https://philtel.org/2022/10/13/installing-a-coinless-payphone-board.html) (the 2110V in a GTE-style housing, its ringer board, grounding the handset's green/TX- wire to the housing to stop a buzz)
- [G-Tel: 2110V printed circuit board](https://payphone.com/Armored-Phone-Circuit-Board.html)
- [G-Tel: payphone conversion kit](https://payphone.com/Pay-Phone/Payphone-Conversion-Kit.html)
