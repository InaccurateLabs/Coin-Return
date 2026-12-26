[Coin Return](../README.md) · [Phones & relays](phones.md) · [v1 reference](hardware-coin-board.md) · [Build v1](build-coin-board.md) · [Assembled v1](coin-board-v1-assembled.md) · **v2 reference** · [Build v2](build-coin-board-v2.md) · [Firmware](payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Board reference: Coin Return v2

> **Status:** v2 is [v1](hardware-coin-board.md) (built and working on one payphone) with the changes listed [below](#whats-new-in-v2). The first v2 boards were ordered 2026-12-19; none has been built yet. The design is in [`Payphone_coin_board_v2/`](https://github.com/InaccurateLabs/Coin-Return/tree/main/Payphone_coin_board_v2). Values marked as measured come from the v1 board in a GTE / Quadrum phone. The rest come from datasheets and arithmetic.

> ⚠️ **Danger: high voltage.** This board makes up to **119 V DC** and stores it in two 120 µF capacitors (C1 and C9, 240 µF in all). That can cause a painful shock, burns and serious injury, and in the wrong circumstances it can kill. Build and test it only if you are experienced with high-voltage circuits, and read [Safety first](#safety-first-high-voltage) before you power it. The board is a hobby prototype, uncertified and provided as is: you build and use it at your own risk.

The Coin Return board connects a payphone's coin mechanism to [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial). It does four jobs:

1. **Fires the coin relay** in either direction, to collect the coins in the hopper or return them. The high voltage for this is made on the board: 52-119 V for the HD550002C relay, or about 19 V for 12-24 V relays.
2. **Reads the coin switches:** 5, 10 and 25 cents, plus a fourth input for another coin or a coin acceptor.
3. **Ground start, as an option,** for coin-first phones that need it (no firmware for it yet): a relay grounds Tip, and a detector sees the phone ground Ring.
4. **Talks to the main board over I²C**, on a 5-wire cable. The high voltage never goes down that cable: it exists only on the Coin Return board and on the short wires to the coin relay.

It plugs into Analog Redial's **J11** I²C accessory header with a cable on v6.1 (the boards being made now) and v7. Before plugging in, check that the main board's +5 V pin meets the Coin Return board's +5 V pin (see [the cable](#8-the-cable-to-the-main-board)).

To build one, follow [Build the Coin Return board v2](build-coin-board-v2.md), which ends with the first power-up and bring-up.

## What's new in v2

| | v1 | v2 |
|---|---|---|
| **Cable pin order (J1, J6)** | 1 GND, 2 SCL, 3 SDA, 4 VIO, 5 +5 V (matches the first five v6 boards' J11) | **J1** (vertical, fitted turned 180°): 1 GND, 2 SCL, 3 SDA, 4 3.3 V (not used), 5 +5 V, like v1. **J6**: 1 +5 V, 2 3.3 V (not used), 3 SDA, 4 SCL, 5 GND (v6.1 and v7's J11 order) |
| **J1** | vertical JST XH (B5B-XH-A) | same part, **fitted turned 180°** so its pin 1 is the GND pad (the pads are the right-angle S5B-XH-A's, same positions and sizes) |
| **Logic supply (VIO)** | taken from the main board over the cable | made on the board by **U5** (3.3 V regulator) from the 5 V input. The main board's 3.3 V pin isn't connected |
| **HV capacitor** | C1, 220 µF 200 V, 18 mm | **C1 + C9**, two 120 µF 200 V, 10 mm, in parallel (240 µF) |
| **Ground start** | none | **K2** relay grounds Tip (from U1 P7), **U6** (LM393) detects Ring grounded; both on **J15** (Tip, GND, Ring) |
| **U1 P0** | coin 4 | coin 4 **or** the Ring detector, chosen with a shunt on **J16** |
| **U4 AIN3** | spare input on J13 | **Ring voltage** (J13 removed) |
| **Assembly** | some surface-mount parts left for you to solder | **JLCPCB places every surface-mount part**; and the relays and 2-pin headers; you fit the other through-hole parts |
| **J12** | 2.54 mm screw terminal | 5.00 mm screw terminal |
| **JP1, C20** | present | removed (U5 makes VIO; C5 covers the 5 V input) |
| **Phone-line spacing** | | J15's Tip and Ring copper kept 0.8 mm from everything else |

The firing circuit, both power stages, the coin inputs and the I²C addresses are the same as v1.

## Safety first: high voltage

**What is dangerous.** With J14 fitted, the board charges C1 and C9 (240 µF, 200 V) to between 52 V and 119 V DC, set by the J7-J9 shunts. At 119 V that is about **1.7 joules**, stored in capacitors that can deliver it in an instant. That is enough for a painful shock, a burn, or a muscle jerk that throws your hand into something else. It is more dangerous across the chest, with wet skin, or for anyone with a heart condition or an implanted medical device. The same voltage reaches the coin relay on the short wires from J2 or J11. With J14 off (the default) the board makes only about 19 V.

**It stays charged after you switch it off.** The bleed resistors need about 35 seconds to take 119 V down to 24 V, and the red HV LED (D7) goes out at about 24 V. That is not a safe voltage, and a failed bleed resistor or LED would hide a charged capacitor. Before you touch the board or the relay wires:

1. Remove the 5 V power, then wait until D7 is dark, and wait a further minute.
2. **Measure across C1 with a meter rated for the voltage.** Wait until it reads under about 5 V.
3. If it doesn't fall, discharge it through a resistor of a few kΩ rated for several watts, held on insulated probes. Never short it with a screwdriver.

**While you work:**

- **Bring it up in stages.** Follow the [bring-up steps](build-coin-board-v2.md#7-first-power-up-and-bring-up). Keep **J14 off** until everything else works, and start from a current-limited 5 V supply.
- **Change shunts and wiring only when the board is unplugged and C1 reads near zero.** That covers J7-J10, J14, J16 and every wire.
- **Match the voltage to the relay.** A 12-24 V coil on the 52-119 V setting burns out the coil and can damage the board.
- **Use one hand** when you must probe a live board, and keep the other away from it. Work dry, with no loose jewellery or stray metal on the bench, and don't work alone.
- **Don't leave it powered and unattended** while it is a prototype, and keep children and pets away from it.
- **Enclose it.** Once it is working, mount it in an insulated housing, insulate and strain-relieve the relay wires, and make sure nobody can reach the board or those wires while it is powered.
- **Don't rely on the firmware for safety.** The board powers up with the high voltage off, the firmware only runs it for a collect or return, and D3 clamps a runaway supply. **Bench test mode** (on by default) stops the relay firing by itself while you test. But the firmware is not a safety system: treat every step as if the supply could come on.
- **The phone line is live too.** J15's Tip and Ring carry the line's battery voltage, and up to about 100 V peak while the phone rings.
- **If you get more than a tingle,** get medical attention even if you feel fine afterwards.

This design has no safety certification (UL, CE or similar). It is a hobby prototype, not a consumer product, and it does not replace electrical safety training. The same applies to anything you connect to it, including the payphone's own wiring.

**No warranty.** The hardware design files and documentation are provided **as is**, without warranty of any kind, express or implied, including fitness for a particular purpose. The author is not liable for injury, death, fire or damage of any kind arising from building or using this board or following this page. See the note in the repository's [`LICENSE`](https://github.com/InaccurateLabs/Analog-Redial/blob/main/LICENSE).

## 1. Overview

```
 Analog Redial (J11)                   COIN RETURN v2
 +5V  --- J1.5 / J6.1 --> F1 --> [stage 1: 5 V -> 20 V] --> [stage 2: 20 V -> HV] --> C1 + C9 (52-119 V)
                         +-> U5 3.3 V regulator = VIO      ^ J14, J7-J9                  |
 SDA  --- J1.3 / J6.3 --+                                                                    |
 SCL  --- J1.2 / J6.4 --+--> U1 TCA9534A (0x39): EN_HV, POL --> K1 polarity relay <---------+
 GND  --- J1.1 / J6.5 |                        FIRE --> Q3 firing switch --> R26 --> GND
                    |                        quarter, dime, nickel <-- J3 / J12
                    |                        P0 <-- J16 <-- coin 4 (J12) or U6 Ring detector
                    |                        P7 (GS) --> Q7 --> K2: Tip to GND (J15)
                    +--> U4 ADS1115 (0x48): HV, 20 V rail, firing current, Ring voltage

 K1 --> J2 / J11 --> the payphone's coin relay
 J15: 1 Tip, 2 GND, 3 Ring (wired to the phone line and the phone's ground wire)
```

| Part | Does |
|---|---|
| **U1** TCA9534A I/O expander, I²C 0x39 | reads the coin inputs; drives EN_HV (supply on), POL (direction), FIRE and GS (ground start) |
| **U2** MC34063, stage 1 | boosts 5 V to a 20 V rail, only while EN_HV is high |
| **U3** UC3843 + Q6, stage 2 | boosts 20 V to the high voltage on C1 and C9; J7-J9 set the voltage |
| **U5** XC6206 | makes the board's 3.3 V logic supply (VIO) from the 5 V input |
| **K1** DPDT relay | picks which coin-relay wire gets HV: collect or return |
| **Q3** with R26 | the firing switch: lets current through the coin relay for the length of the pulse, and R26 measures it |
| **K2** DPDT relay | ground start: grounds the line's Tip while P7 is high |
| **U6** LM393 comparator | ground start: pulls RING_DET low while the phone grounds Ring |
| **U4** ADS1115 module (optional) | measures HV, the 20 V rail, the firing current and the Ring voltage |
| **D8-D13, D15, D21, D22** | small green LEDs: one per coin input (blinks with a coin), one each for FIRE, POL, EN_HV and K2, and D22 while Ring is grounded |
| **D7** | red HV LED, lit above about 24 V |

**Safe at power-up.** Pull-downs hold EN_HV, POL, FIRE and GS low until the firmware drives them, so nothing fires, K2 stays off and there is no high voltage until the firmware asks for it. The supply runs only for a collect or return, then turns off again.

## 2. Connectors and jumpers

The payphone has two separate cables for this board: a 4-wire one from the coin switches and a 3-wire one from the coin relay.

| Ref | Part | Pins |
|---|---|---|
| **J1** | JST XH 5-pin, vertical (B5B-XH-A), fitted turned 180° | **1 GND, 2 SCL, 3 SDA, 4 3.3 V (not connected), 5 +5 V**: the main board cable. The board's square pad 1 is the +5 V end, which takes the connector's pin 5 |
| **J6** | 5-pin header, 2.54 mm | the same five signals in parallel with J1, but numbered the other way: **1 +5 V, 2 3.3 V, 3 SDA, 4 SCL, 5 GND**. Fit J1 or J6, not both |
| **J2** | Molex KK 396, 3-pin | **coin relay cable** (HD550002C): 1 green, 2 red (not connected), 3 white |
| **J11** | 3-pin screw terminal, 5.08 mm | the coin relay instead of J2: 1 coil A, 2 common (two-coil relays only, see J10), 3 coil B |
| **J3** | Molex KK 396, 4-pin | **coin switch cable**: 1 blue nickel, 2 red dime, 3 white quarter, 4 green common |
| **J12** | 5-pin screw terminal, 5.00 mm | coin inputs instead of J3: 1 GND, 2 coin 4, 3 quarter, 4 dime, 5 nickel |
| **J15** | 3-pin screw terminal, 5.08 mm | ground start: **1 Tip, 2 GND, 3 Ring** ([section 7](#7-ground-start)) |

| Jumper | What it does |
|---|---|
| **J14** | **HV boost.** With no shunt (the default), stage 2 can't run and HV stays at about **19 V** whatever the firmware does, which suits 12-24 V coils. Fit it for the HD550002C and other high-voltage relays; J7-J9 then set the voltage |
| **J7-J9** | with J14 fitted, set the high voltage (table below) |
| **J10** | two-coil relays only: ties J11 pin 2 to HV, so the common wire is positive and K1 picks the coil |
| **J16** | **what U1's P0 reads.** Shunt on **1-2**: coin 4 (J12 pin 2), as on v1. Shunt on **2-3**: the Ring detector. No shunt: P0 reads idle |

| Shunts fitted | HV (about) |
|---|---|
| none (no J14) | **19 V**, stage 2 off |
| J14 | **52 V** |
| J14 + J9 | 60 V |
| J14 + J8 | 78 V |
| J14 + J8 + J9 | 85 V |
| J14 + J7 | 87 V |
| J14 + J7 + J9 | 94 V |
| J14 + J7 + J8 | 112 V |
| J14 + J7 + J8 + J9 | **119 V**, the maximum |

Every combination is valid, and the same table is printed on the board. A missing or loose shunt gives a lower voltage, never a higher one. The HD550002C moves at about 60 V on the bench, but in the GTE / Quadrum phone, with its levers attached, it needs **87 V (J14 + J7)** (measured on v1). Start a new relay at 60 V and go up until the flap moves all the way.

## 3. The I²C bus and the logic supply

| Device | Address |
|---|---|
| ES8388 codec (main board) | 0x10 |
| TCA9534A, the main board's expander (v6 and later) | 0x38 |
| **U1** TCA9534A (Coin Return board) | **0x39** |
| **U4** ADS1115 (Coin Return board) | **0x48** |

The main board has the I²C pull-ups, so the Coin Return board's own (R42, R43) aren't fitted. Fit them only to use the board with a host that has none.

**VIO is made on the board.** U5 makes 3.3 V from the 5 V input, after F1, and U1, U4, U6 and the LEDs run from it. On v1 the logic ran from the main board's 3.3 V over the cable, and a poor crimp or a clone ESP32 module's small regulator could pull it low. The main board's 3.3 V pin (J1 pin 4, J6 pin 2) is on the connector but not connected to anything. The I²C lines work at 3.3 V, which suits Analog Redial and any other 3.3 V host. A 5 V-only host needs a level shifter.

## 4. The high-voltage supply

**Stage 1 (U2, MC34063)** boosts 5 V to 20 V. It has no enable pin, so EN_HV switches the bottom of its feedback divider (Q1). With EN_HV low the converter stops, and the rail idles at about 4.6 V (a boost converter always passes its input through).

**Stage 2 (U3, UC3843, with Q6 and L2)** boosts 20 V to HV on C1 and C9 (2 × 120 µF, 200 V). It runs from the 20 V rail through J14, so it stops by itself when stage 1 is off. It charges the capacitors at about 2 W: a fraction of a second to 60 V, about a second to 119 V.

**Protection:**

- **D3** (SMBJ130A) clamps HV if the feedback loop fails, below the 200 V parts' limit.
- **Bleed resistors** across C1 drain it after EN_HV drops; D7 goes out at about 24 V.
- **F1**, a 1.1 A resettable fuse, on the 5 V input.

**Supply current:** charging the capacitors draws about 1 A peaks from the 5 V input for up to a second. When idle, the board draws a few mA.

## 5. Firing the relay

A collect or return runs this sequence:

1. Set **POL** (K1's direction: which coin-relay wire gets HV).
2. Raise **EN_HV** and wait for HV, which U4 reads.
3. Pulse **FIRE**: Q3 lets current through the coin relay for the pulse length. The default is 100 ms, enough for the HD550002C: its coil is about 1.1 kΩ and very inductive, so the current builds over about 65 ms and the armature moves at about 65-70 ms (measured).
4. Drop FIRE, then EN_HV.

K1 only switches while no current flows, so its contacts never break the coil current. U4 measures the firing current across R26, and the HV drop on the capacitors, so the firmware can tell whether the relay fired. It drops FIRE early if the current looks like a short. **D14** catches the coil's kick when Q3 turns off.

| POL | Coil A (J2/J11 pin 1, green) | Coil B (J2/J11 pin 3, white) |
|---|---|---|
| low (at power-up) | HV | return (through Q3) |
| high | return (through Q3) | HV |

If a relay moves the wrong way, tick **"Collect and return are the wrong way round"** rather than rewiring.

**The HD550002C switches itself off.** A contact in series with its coil opens as it operates, and stays open while the coin flap is down. The flap stays down after a fire until the next coin pushes it back up, so a second Collect or Return in a row draws no current and does nothing; the firmware reports "no current (latched down?)".

**Two-coil relays** (separate collect and return coils on a common wire): wire them to J11 with the common on pin 2, and fit J10. The common is then always HV, and K1 picks which coil fires.

## 6. Coin inputs

- The phone's coin switches are passive: green is the common, and it closes briefly to white, red or blue for a quarter, dime or nickel. The board ties the common to GND and pulls each line up to VIO, so a closure reads low.
- Each line has a 1 ms RC filter and its own LED. The firmware polls every 3 ms and debounces. On the GTE / Quadrum phone each switch closes for 40-95 ms per coin (measured).
- **Coin 4** (J12 pin 2) is wired the same, for a 50¢ or $1 switch, a coin-present switch or a coin acceptor's pulse output. It reaches U1's P0 only with J16's shunt on **1-2**. Set what it's worth on the Coin Return board card (0 means log it only).
- A Schottky diode (D16-D19) in each input lets the inputs take a switch to GND, an open-collector output or a logic output of **any voltage up to 40 V**, all active low. An active-high output needs its own inverter, and the inputs aren't protected against a negative voltage.

## 7. Ground start

Coin-line phones built for the telephone company's coin lines (coin-first ones in particular) use ground start instead of a plain loop:

- **Phone to line:** to ask for dial tone, the phone grounds **Ring**. The line sees Ring grounded with no loop current.
- **Line to phone:** for an incoming call, the line grounds **Tip** before ringing.

**J15** connects to the phone line in parallel, alongside the line from Analog Redial to the phone:

| J15 pin | Connect to |
|---|---|
| **1 Tip** (green) | the line's Tip |
| **2 GND** | the payphone's ground wire. This is board ground: the phone grounds Ring to it |
| **3 Ring** (red) | the line's Ring |

**K2, grounding Tip.** U1's P7 (net GS) drives K2 through Q7. While K2 is on, its contact joins Tip to GND, and D21 lights.

**U6, sensing Ring.** Ring feeds a divider, R63 + R64 (2 MΩ, two 1206 resistors for the line voltage), offset by R65 to 3.3 V and R66 to GND. Its output, RING_SNS, is about 0.81 V when Ring is at ground and 0.22 V when Ring is at −48 V. The 2 MΩ loads the line by about 25 µA. The comparator U6A trips when Ring rises above about −12 V and releases below about −19 V (R69 gives the hysteresis). Its output, **RING_DET**, goes **low while Ring is grounded**, and D22 lights. RING_SNS also goes to U4's AIN3, so the firmware can read the Ring voltage itself when U4 is fitted. With the shunt on **J16 2-3**, RING_DET reaches U1's P0. U6 doesn't need U4, so a board without the ADS1115 still detects Ring grounded.

| Ring (to GND) | RING_SNS / AIN3 | D22, RING_DET |
|---|---|---|
| not connected | about 0.82 V | on, low |
| grounded (0 V) | about 0.81 V | on, low |
| −24 V | about 0.51 V | off, high |
| −48 V | about 0.22 V | off, high |

Notes:

- **With nothing on J15 pin 3, D22 is lit.** An unconnected Ring reads the same as a grounded one, so a board that doesn't use ground start shows D22 on. That's normal.
- **The detector needs the line's idle Ring to be at least about 20 V below ground.** Measure J15 pin 3 against pin 2 with the phone on-hook; the [bring-up](build-coin-board-v2.md#step-7-ground-start-hardware-optional) has the steps.
- **Ringing, and reversed line polarity, also move Ring,** so D22 flickers while the phone rings. Ground-start firmware has to ignore RING_DET at those times and check for loop current.

**Firmware:** there is no ground-start support yet. The firmware drives P7 low, so K2 never switches. It treats P0 as coin 4, so leave J16 on **1-2** until ground start is supported. The Ring voltage is in the `ain3_mv` field of `http://<board>/api/payphone`.

## 8. The cable to the main board

The cable carries only 5 V, 3.3 V (unused here), GND, SDA and SCL. The only wires with high voltage are the short ones from J2 or J11 to the relay.

| Main board | J11 pin order | Cable to J1 (vertical, turned 180°) | Cable to J6 |
|---|---|---|---|
| Analog Redial **v6.1** (the boards being made now; right-angle J11) and **v7** | 1 +5 V, 2 3.3 V, 3 SDA, 4 SCL, 5 GND | **reversed**: pin 1 to pin 5, 2 to 4, 3 to 3, 4 to 2, 5 to 1 | straight: pin 1 to pin 1 |

> ⚠️ **Before you plug in, verify the +5 V side:** the main board's J11 +5 V wire must land on the Coin Return board's +5 V pin (**J1 pin 5**, or J6 pin 1), and GND on GND (J1 pin 1, or J6 pin 5). Check with a meter on the unpowered cable. **A straight (pin 1 to pin 1) cable on J1 puts 5 V on the Coin Return board's ground** and can damage both boards, so don't reuse a cable made for the earlier numbering. The v6 and v6.1 silkscreens both read "v6"; a right-angle J11 is a v6.1.

**Why J1 is turned 180°.** Looking into the opening of the old right-angle J1 and of v6.1/v7's J11, GND (pin 5) was on the right of both. With the boards facing each other, an untwisted ribbon joins the right side of one connector to the left side of the other, so a pin 1 to pin 1 cable needed a half twist. Turning J1 so its pin 1 is GND makes the cable a reversed one (pin 1 to pin 5) that lies flat with no twist, as on Coin Return v1.

JST XH headers are keyed, so the plug only goes in one way, and a ready-made cable joins either pin 1 to pin 1 ("same direction") or pin 1 to pin 5 ("reverse direction"). Pin numbers decide what connects, whatever the header style: vertical and right-angle headers, or one of each, all work the same. On the plain 2.54 mm header (J6), a Dupont housing can be turned round, so line up the +5 V wire with the +5 V pin (labelled on the silkscreen) at both ends.

- **Up to about 1 m** works at the firmware's 100 kHz I²C speed.
- **Twist SDA and SCL each with a ground wire,** or use shielded pairs, so the cable doesn't pick up the converters' switching noise.
- **Use 24 AWG or thicker** for 5 V and GND: charging the capacitors draws about 1 A peaks.
- If the main board's audio codec loses its settings when the cable is touched, the cable is loading the bus: an I²C buffer (TCA4307 or PCA9517 class) at the main-board end fixes that.

## 9. Ordering

**Wait for the first boards to be tested before ordering your own.** JLCPCB makes the board and places **all the surface-mount parts**, from the files in [`Payphone_coin_board_v2/jlcpcb/production_files/`](https://github.com/InaccurateLabs/Coin-Return/tree/main/Payphone_coin_board_v2/jlcpcb/production_files) (gerbers, BOM and placement). Several of them (U3, D3, F1, C5, C7, C14 and others) are JLCPCB Extended parts, which add a small setup fee each. It also solders the 2-pin jumper headers and both relays (K1, K2). You fit the rest: C1 and C9, the connectors, J16 and U4 (a ready-made ADS1115 module). The parts list is in the [build guide](build-coin-board-v2.md#3-parts-to-buy).

C5, C7 and C14 have dual footprints: they also take an 8 mm through-hole 100 µF 50 V capacitor with 3.5 mm leads, if you'd rather leave them off the JLCPCB order.

## 10. Firmware

The firmware is on Analog Redial's **Payphone** tab (Settings → Payphone, marked Experimental), the same as for v1. It has three panes: **Settings**, **Log** and **Bring-up**. The Coin Return board firmware drives v1 and v2 the same way. The [build guide](build-coin-board-v2.md#7-first-power-up-and-bring-up) walks through the first power-up with it.

## See also

- [Build the Coin Return board v2](build-coin-board-v2.md): the parts to buy, assembly, and the first power-up and bring-up
- [Board reference: Coin Return v1](hardware-coin-board.md) and [its build guide](build-coin-board.md)
- [Ground-start notes](https://github.com/InaccurateLabs/Coin-Return/blob/main/docs/ground-start.md): the design background and the firmware plan
- [Payphone firmware](https://github.com/InaccurateLabs/Coin-Return/blob/main/docs/payphone-firmware.md): the Payphone tab and the Coin Return board's driver
- [Coin Return home](https://github.com/InaccurateLabs/Coin-Return/blob/main/README.md): the pieces, status, what each known payphone needs
- [telesfor.org payphone wiki](https://telesfor.org/payphones/doku.php?id=smart): smart (COCOT) and coin-line payphones, and how to identify one
