[Coin Return](../README.md) · [Phones & relays](phones.md) · [v1 reference](hardware-coin-board.md) · [Build v1](build-coin-board.md) · [Assembled v1](coin-board-v1-assembled.md) · [v2 reference](hardware-coin-board-v2.md) · **Build v2** · [Firmware](payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Build the Coin Return board v2, step by step

> This page is for the **v2** board, and takes it from the JLCPCB order to a board that collects and returns coins. How the board works, and every connector and jumper, are in the [v2 board reference](hardware-coin-board-v2.md). Read its [safety section](hardware-coin-board-v2.md#safety-first-high-voltage) first. The first v2 boards were ordered 2026-12-19 and haven't been built yet. The steps come from v1 (built and working) and the v2 design.

> ⚠️ **This board makes up to 119 V DC and stores it in C1 and C9 (240 µF).** Build it with the 5 V supply disconnected. Leave **J14 (the HV boost) without a shunt** until everything else works, and discharge the capacitors before you touch the board after any test.

## 1. Order the board

Order the board from JLCPCB with assembly, using the files in [`Payphone_coin_board_v2/jlcpcb/production_files/`](https://github.com/InaccurateLabs/Coin-Return/tree/main/Payphone_coin_board_v2/jlcpcb/production_files): the gerber zip, the BOM and the placement (CPL) file. JLCPCB places **every surface-mount part**, including U3 (UC3843), D3 (SMBJ130A), F1 (fuse) and the 100 µF capacitors C5, C7 and C14. It also solders **the 2-pin headers (J7-J10, J14) and both relays (K1, K2)** by hand, at about $0.02 a joint. In JLCPCB's placement preview, check that the polarized parts sit the right way round on their outlines: the diodes, LEDs, the electrolytic capacitors, the pin-1 dots on U1, U2, U3 and U6, and the relays' marked end. The other connectors, C1, C9 and U4 aren't in the files: you fit those.

## 2. Choose your build

| Choice | Options |
|---|---|
| **Main board cable** | J1 (vertical JST XH 5-pin, fitted turned 180°) or J6 (5-pin 2.54 mm header): the same five signals, numbered opposite ways. A **reversed** cable (pin 1 to pin 5) from J1 to a v6.1 or v7; a straight one from J6. See [the cable](hardware-coin-board-v2.md#8-the-cable-to-the-main-board) |
| **Relay connector** | J2 (Molex KK 396, for the phone's own cable) or J11 (screw terminal, 5.08 mm), not both |
| **Coin switch connector** | J3 (Molex KK 396, for the phone's own cable) or J12 (screw terminal, 5.00 mm; adds the fourth coin input), not both |
| **Relay type** | a high-voltage relay such as the HD550002C needs the J14 shunt and one of the J7-J9 settings; 12-24 V coils leave J14 empty. A two-coil relay also needs J10 and J11 |
| **Ground start** | only for a phone that needs it: fit J15 (JLCPCB fits K2). Everything else on the board works without them |
| **ADS1115 (U4)** | optional: it adds readings (HV, the 20 V rail, firing current, Ring voltage). Fit it in a socket so it can be swapped |

## 3. Parts to buy

JLCPCB fits the surface-mount parts, the 2-pin headers and both relays. These are the parts you buy and solder, for one board. Check stock and price before ordering.

| Qty | Part | Example | Notes |
|---:|---|---|---|
| 2 | **C1, C9** 120 µF 200 V, 10 mm diameter, about 41 mm tall, 5 mm lead spacing | [Chemi-Con EKXJ201ELL121MJ40S](https://www.digikey.com/en/products/detail/chemi-con/EKXJ201ELL121MJ40S/3528934) | Through-hole electrolytic, **polarized**. 100 µF 200 V of the same size also works |
| 1 | **J2** Molex 0026604030, KK 396, 3-pin | [0026604030](https://www.digikey.com/en/products/detail/molex/0026604030/96502) | Coin relay cable. Or J11 |
| 1 | **J3** Molex 0026604040, KK 396, 4-pin | [0026604040](https://www.digikey.com/en/products/detail/molex/0026604040/197447) | Coin switch cable. Or J12. Read the [J3 note](#step-3-connectors) before fitting |
| 1 | **J1** JST B5B-XH-A, 5-pin, 2.50 mm, vertical | [B5B-XH-A](https://www.digikey.com/en/products/result?keywords=B5B-XH-A) | Main board cable (mates with an XHP-5 housing). Fitted **turned 180°** on the right-angle pads, see Step 3. Or J6 |
| 1 | **J11** 3-pin screw terminal, 5.08 mm (optional) | Phoenix MKDS 1,5/3-5,08, or [screw terminals](https://www.aliexpress.us/item/3256809025211496.html) | Relay cable instead of J2 |
| 1 | **J15** 3-pin screw terminal, 5.08 mm (ground start only) | the same part as J11 | Tip, GND, Ring |
| 1 | **J12** 5-pin screw terminal, 5.00 mm (optional) | MaiXu MX126-5.0-05P, or any 5.00 mm 5-pin terminal | Coin inputs instead of J3; adds coin 4 |
| 1 | **U4** ADS1115 module (optional) | [ADS1115 module](https://www.aliexpress.us/item/3256806547330256.html) | A breakout with a 10-pin header |
| 1 | **U4 socket**, 1 × 10 female header (optional) | [Sullins PPTC101LFBN-RC](https://www.digikey.com/en/products/detail/sullins-connector-solutions/PPTC101LFBN-RC/810149) | |
| | **J16** 3-pin and **J6** 5-pin headers, 2.54 mm, and 2.54 mm shunts | generic | J6 only if you're not using J1. One shunt for J16, one each for J14 and J7-J9 as needed |

The phone's own plugs mate with J2 and J3. If you build a cable instead, match the housing to the header you chose.

## 4. Tools

- Soldering iron and solder
- Flush cutters
- Multimeter (continuity and DC volts, rated for the high voltage if you'll probe C1)
- A current-limited 5 V supply for the first power-up, or the main board's own 5 V
- A 1 kΩ resistor and a few clip leads (for the ground-start check)
- A 100 Ω 5 W resistor, or a 12-24 V relay coil (for the first firing test)

## 5. Assembly

Look the board over first. Every surface-mount part, the 2-pin headers (J7-J10, J14) and the relays (K1, K2) should be in place, with no solder bridges on U1 (TSSOP-16) or the SOIC-8 chips (U2, U3, U6).

Fit the through-hole parts lowest first and tallest last, so the board sits flat on the bench. For each part, place it, check that it's flat and the right way round, and solder one pin. Check again, then solder the rest.

### Step 1: pin headers

JLCPCB has fitted the 2-pin headers (J7-J10, J14). Fit J16 (3-pin) and, if you're using it rather than J1, J6 (5-pin). Push each in from the top, solder one pin, check it's square, then the others.

Fit **one shunt, on J16 pins 1-2** (coin 4), and no other shunt yet.

### Step 2: U4's socket (optional)

Solder the 1 × 10 socket. Leave the ADS1115 module out for now; the board works without it.

### Step 3: connectors

Fit the connectors you chose in [section 2](#2-choose-your-build):

- **J1** (vertical JST XH 5-pin), if you're not using J6. The board's pads and outline are for a right-angle part: fit the vertical part **turned 180°**, so its pin 1 is on the GND pad, the end away from the square pad (the square pad is +5 V, which takes the connector's pin 5)
- **J2** (relay, KK 396 3-pin) or **J11** (relay, screw terminal)
- **J3** (coin switches, KK 396 4-pin) or **J12** (coin inputs, screw terminal)
- **J15** (Tip, GND, Ring), for ground start

Put the screw terminals' wire openings on the side where the wires come in.

> **J3: fit the header turned 180° from its silkscreen outline,** with its polarizing wall facing the board edge. The outline is drawn the wrong way round, as on v1: fitted as drawn, the phone's plug hits the wall instead of sliding over it. The pins are the same either way, so pin 1 is still pin 1. J2 is correct as drawn.

### Step 4: C1 and C9

C1 and C9 are **polarized**. The **negative** side (the stripe down the can, and the shorter lead) goes to the pad marked **−**/GND. A capacitor fitted backwards and charged to 119 V can burst, so check both twice before soldering, then trim the leads.

### Step 5: U4

Plug the ADS1115 module into its socket with its pin labels matching the silkscreen.

## 6. Check before power

1. **Bridges:** check for solder joining neighbouring pins, above all on the KK headers, the socket and the relays.
2. **Polarity:** C1 and C9 with the negative side to GND.
3. **Shorts:** with the meter on continuity and **no power connected**, +5 V to GND and the 20 V rail to GND both read open, or a few kΩ (not near zero). HV to GND reads high, because of the bleed resistors.
4. **Shunts:** only J16 (on 1-2). J14, J7-J9 and J10 are open.
5. **The cable, +5 V side:** J1 is numbered **1 GND, 2 SCL, 3 SDA, 4 3.3 V, 5 +5 V** (J6 is the other way round: 1 +5 V ... 5 GND). With everything unpowered, use a meter to check that the main board's J11 +5 V pin connects to J1 pin 5 (or J6 pin 1), and its GND to J1 pin 1 (or J6 pin 5). That's a **reversed** cable (pin 1 to pin 5) from J1 to a v6.1 or v7 ([details](hardware-coin-board-v2.md#8-the-cable-to-the-main-board)).

## 7. First power-up and bring-up

> ⚠️ **Read the [safety section](hardware-coin-board-v2.md#safety-first-high-voltage) before powering the board.** Start with J14 off, and finish each step before adding voltage. Never skip ahead to high voltage.

The firmware is on [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)'s **Payphone tab** (Settings → Payphone), with three panes: **Settings**, **Log** and **Bring-up**. The Bring-up pane walks through the steps below as a checklist, and marks each one pass or fail from the board's own readings.

**Bench test mode** (top of the Bring-up pane) is on by default. While it is on, the relay never fires by itself, whatever coins or calls do, but the test buttons work. Leave it on until the phone is fully tested.

### Step 1: power and the logic supply (no relay, no shunts but J16)

1. Don't connect the relay yet.
2. Connect the 5-wire cable to the main board's J11 (checked as in section 6), and power the main board. **Nothing should get warm.**
3. Measure **VIO**: 3.3 V (3.2-3.4 V) from U4's VDD pin, or C30's VIO pad, to GND. U5 makes it from the 5 V input, so this also shows the 5 V wire is good.
4. The green LEDs D11-D13 (FIRE, POL, EN_HV) and D21 (K2) stay dark. D22 is lit if nothing is on J15 pin 3; that's normal.

### Step 2: I²C and idle readings

1. On the Payphone tab → Settings, turn on the Payphone features, pick the phone on the **Phone type** card, and tick **"A Coin Return board (coins and relay) is installed"**.
2. The Bring-up pane should show **U1 and U4 answering** (U4 only if fitted) and the 20 V rail at about **4.6-4.9 V**, with HV a little lower: both stages pass the 5 V through while idle.

If U1 or U4 doesn't answer, check SDA and SCL in the cable first (pins 3 and 4 on the Coin Return board), then that VIO is 3.3 V.

### Step 3: coin switches

Plug the phone's coin switch cable into J3 (or wire J12). Close each coin switch by hand, or drop a coin: the Bring-up pane shows it, the input's LED blinks, and the Log pane counts it.

| Input | J3 pin, wire | J12 pin | LED |
|---|---|---|---|
| nickel | 1, blue | 5 | D8 |
| dime | 2, red | 4 | D9 |
| quarter | 3, white | 3 | D10 |
| coin 4 | | 2 | D15 (counts only with J16 on 1-2) |
| common (GND) | 4, green | 1 | |

If a coin registers on the wrong input, two wires are swapped in the plug. A plug forced in backwards gives a telltale pattern: the nickel still counts, but the dime and quarter don't. The **Coin switch capture** card (below step 3 of the Bring-up pane) measures how long each switch stays closed and how it bounces.

### Step 4: low-voltage test (J14 off, about 19 V)

1. Press **"HV on for 10 s"**. The 20 V rail should read about **20 V** and HV about **19 V**. Check both with a meter. D7 stays dark at 19 V.
2. Connect a **100 Ω 5 W resistor** or a **12-24 V relay coil** across J11 pins 1 and 3 (or J2), then press Collect and Return. The board should read a firing current each time, and K1 should click between them. This proves the firing path before you go to high voltage.

### Step 5: high voltage, starting low

> ⚠️ **From here on, C1 and C9 charge to dangerous voltages.** Don't touch the board, the relay wires or the capacitors' leads while HV is on. After each test, wait for D7 to go dark, then **measure across C1 with a meter** before touching anything. Change shunts only with the board unplugged.

Connect the coin relay, then add shunts **one step at a time**, starting from the lowest voltage.

| Step | Shunts | HV (about) | What to check |
|---|---|---|---|
| 5a | **J14** | **52 V** | HV on for 10 s; compare the Bring-up pane with a meter. The relay may not move yet |
| 5b | **J14 + J9** | **60 V** | Try Collect, and watch the coin flap. If it moves all the way, stop here |
| 5c | **J14 + J8** | **78 V** | If the flap didn't move at 60 V |
| 5d | **J14 + J7** | **87 V** | What the GTE / Quadrum phone needs, with its levers attached |
| 5e | higher | up to **119 V** | Only if the relay still doesn't move; see the [voltage table](hardware-coin-board-v2.md#2-connectors-and-jumpers) |

Go up in voltage before lengthening the pulse. **Drop a coin between tests** to reset a relay that switches itself off: the HD550002C's own contact opens when it operates, and the next coin pushes the flap back up.

### Step 6: Collect and Return directions

1. Press **Collect**: the coin flap should swing to the **coin box** side.
2. Press **Return**: the flap should swing to the **coin return** side.
3. If they're the wrong way round, tick **"Collect and return are the wrong way round"** on the Coin Return board card instead of rewiring.

After each Collect or Return, the Bring-up pane plots the coil current through the pulse, with HV beside it, so you can see when the relay's own contact cuts the current and how far HV sagged.

### Step 7: ground-start hardware (optional)

Only for a phone that uses ground start, with K2 and J15 fitted. There is no ground-start firmware yet, so this step checks the hardware only.

1. **Unplug the board.** Wire J15 pin 1 to the line's Tip, pin 3 to the line's Ring (in parallel with the phone), and pin 2 to the payphone's ground wire.
2. Power up with the phone on-hook. **Measure J15 pin 3 (Ring) against pin 2 (GND):** it should read about −20 to −50 V. D22 should be **off**. If Ring is near 0 V or positive when idle, the detector can't tell idle from grounded on this line: stop and report it.
3. If U4 is fitted, `http://<board>/api/payphone` shows `ain3_mv` at about 200-520 mV.
4. Ground Ring through a **1 kΩ resistor** to J15 pin 2, as the phone would. D22 lights, and `ain3_mv` rises to about 750-810 mV. Remove the resistor: D22 goes out.
5. Optional, to check that U1 reads the detector: set coin 4's value to 0 (log only) on the Coin Return board card, unplug the board, move J16's shunt to **2-3**, and repeat step 4. The Log pane shows a coin 4 closure. **Move the shunt back to 1-2 afterwards.** Until the firmware supports ground start, it reads P0 as coin 4.

K2 can't be tested from the web UI yet: the firmware holds P7 low, so K2 and D21 stay off.

### Step 8: full test with coins

1. Turn **Bench test mode** off.
2. Lift the handset. The board plays the deposit message.
3. Drop coins. The Log pane shows each coin, and each collect or return with its reason.
4. Make a call and hang up. With the default settings, the coins are collected when the call is answered. Hang up with no answered call and they are returned.

## 8. Troubleshooting

### A coin isn't counted

| What you see | Likely cause |
|---|---|
| Nothing on any input | the cable or a crimp: check each wire end to end |
| Nickel works, dime and quarter don't | the J3 plug is in backwards |
| A coin shows on the wrong input | two wires swapped in the plug |
| "Too short" closures | the switch closes for under 3 ms: measure it with the Coin switch capture |
| Coin 4 never counts | J16's shunt isn't on 1-2 |
| Coin 4 counts by itself, or reads held | J16's shunt is on 2-3 (the Ring detector) |

### The board is flaky or stops answering

| What you see | Likely cause |
|---|---|
| "Coin Return board stopped answering", then "answering" | SDA, SCL or GND intermittent at a crimp |
| VIO under 3.2 V | the 5 V input is sagging (a thin or poorly crimped 5 V or GND wire), or U5 has a problem |
| "lost power" or "lost its settings" when K1 clicks or stage 1 starts | the 5 V supply or its wires sag under the load (about 1 A peaks) |
| The 20 V rail and HV read wrong compared with a meter | U4 not seated in its socket |

### The relay doesn't move

| What you see | Likely cause |
|---|---|
| HV reads right, but no current | no relay connected, or the relay cable is open: check continuity through the coil |
| Current flows, but the flap doesn't move | not enough voltage: go up one shunt step |
| "No current (latched down?)" on a second fire | the relay switched itself off: drop a coin to reset the flap |
| HV collapses at once | a short in the relay wiring: check J2/J11 |

---

**Next: [Coin Return v2 board reference](hardware-coin-board-v2.md)**: how the board works, every connector and jumper, and ground start.
