[Coin Return](../README.md) · [Phones & relays](phones.md) · [v1 reference](hardware-coin-board.md) · [Build v1](build-coin-board.md) · **Assembled v1** · [v2 reference](hardware-coin-board-v2.md) · [Build v2](build-coin-board-v2.md) · [Firmware](payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Coin Return v1, assembled: wiring and bring-up

This page is for an **assembled and tested** Coin Return v1 board: how to cable it to [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial), wire it to the payphone, and bring it up. You don't need to solder anything. If you're building a bare board yourself, use the [build guide](build-coin-board.md) instead.

> **Warning: high voltage.** The board makes up to **119 V DC** and stores it in a 220 µF capacitor (C1). That can cause a painful shock, burns and serious injury. Read [Safety first](hardware-coin-board.md#safety-first-high-voltage) before you power it. The board is a hobby prototype, uncertified and provided as is.

## 1. What you need

- **An [Analog Redial main board](https://github.com/InaccurateLabs/Analog-Redial/blob/main/docs/board.md), v6 or later**, with the J11 I²C accessory header fitted, and firmware with the **Payphone** tab (Settings → Payphone).
- **A 5-wire cable** from the main board's J11 to the Coin Return board's J1. **Which cable depends on your main board version: see [section 3](#3-the-cable-to-analog-redial).**
- **A payphone with a coin relay and coin switches** wired to plugs that fit J2 and J3 (the GTE / Quadrum phone's own cables plug straight in). See [section 4](#4-wiring-the-payphone).
- A **multimeter** rated for at least 200 V DC, for the safety check on C1.

## 2. What's on the board

![Coin Return v1 with its connectors labelled](pics/Coin_Return_v1_annotated.jpg)

Every part is fitted, and the board has passed the bring-up below on the bench at low voltage (J14 off). **No shunts are fitted** on J7-J10 or J14: the board ships in its safe, about 19 V state.

| Connector | What it's for |
|---|---|
| **J1** JST XH 5-pin | Cable to Analog Redial's J11 |
| **J6** 5 holes beside J1 | The same five signals in the same order, for a 2.54 mm header if you'd rather use one |
| **J2** Molex KK 396, 3-pin | The coin relay cable |
| **J3** Molex KK 396, 4-pin | The coin switch cable |
| **J7-J9, J14** 2-pin headers | High-voltage setting ([section 5](#5-setting-the-voltage)) |
| **J10** 2-pin header | Two-coil relays only. Leave it open |
| **U4** ADS1115 module, in a socket | Measures HV, the 20 V rail and the firing current |

### The hand-fitted parts and which way they face

JLCPCB places most of the small parts. Seven larger surface-mount parts are fitted by hand, and four of them only work one way round. You don't need to touch them; this is so you can check the board, or replace a part.

| Ref | Part | Direction |
|---|---|---|
| **F1** | 1812L110PR, 1.1 A resettable fuse | No polarity |
| **U3** | UC3843, SOIC-8 | The **pin-1 dot** on the chip matches the dot/corner of the outline |
| **D3** | SMBJ130A TVS diode | The **band (cathode) toward HV**, the C1 side |
| **C5, C7, C14, C20** | 100 µF 50 V electrolytics | The can's **black bar is negative**, away from the **+** on the silkscreen |
| **C1** | 220 µF 200 V (through-hole) | The **stripe (negative)** to the GND pad |

![F1 fitted between the 5 V input header and the C5 and C20 pads](pics/build-coin-board/coin-F1.png) *F1 (marked E110), between the input header and the C20 and C5 pads. C20 and C5 have their **+** pads toward the top of the photo.*

![U3 fitted, with its pin-1 dot at the top left](pics/build-coin-board/coin-U3.png) *U3, the UC3843: the pin-1 dot is at the top left of the chip.*

![D3 fitted with its band toward the top, beside L2](pics/build-coin-board/coin-D3.png) *D3, the SMBJ130A: the band is at the top end, toward the HV side. D2 below it is placed by JLCPCB.*

**J3 is fitted turned 180° from its silkscreen outline,** on purpose: the v1 outline is drawn backwards, and turning the header lets the phone's plug slide on. The pin numbers are unchanged.

## 3. The cable to Analog Redial

> **Check this before you plug in.** Analog Redial v6.1 and v7 number J11 the other way round from the first v6 boards. Coin Return v1 matches the **first v6 boards**, so **v6.1 and v7 need a reversed cable**. A cable the wrong way round puts 5 V on the Coin Return board's ground.

| Coin Return v1, J1 | Signal | v6 (first five boards, vertical J11) | v6.1 and v7 (right-angle J11) |
|---|---|---|---|
| 1 | GND | pin 1 | pin 5 |
| 2 | SCL | pin 2 | pin 4 |
| 3 | SDA | pin 3 | pin 3 |
| 4 | VIO (the main board's 3.3 V) | pin 4 | pin 2 |
| 5 | +5 V | pin 5 | pin 1 |
| | **Cable** | **straight** (1 to 1) | **reversed** (1 to 5) |

**Tell them apart:** both v6 and v6.1 read "v6" on the silkscreen. A **vertical** J11 is v6; a **right-angle** J11 is v6.1. v7 says v7.

**Before the first power-up, check with a meter** (both boards unpowered, cable connected): the Coin Return board's J1 pin 5 beeps to the main board's +5 V, and J1 pin 1 beeps to its GND.

Cable notes:

- JST **XHP-5** housings with crimps at both ends, **24 AWG or thicker** (charging C1 draws about 1 A peaks on 5 V and GND).
- **Up to about 1 m.** Keep SDA and SCL beside a ground wire, or twist them with it.
- A bad crimp is the most common fault. Check each wire end to end (under 1 Ω) and tug each pin in its housing.

## 4. Wiring the payphone

**Unplug the 5 V and check C1 is discharged before you connect or disconnect anything here.**

### J3: coin switches

| J3 pin | Coin | GTE / Quadrum wire |
|---|---|---|
| 1 | nickel | blue |
| 2 | dime | red |
| 3 | quarter | white |
| 4 | common (GND) | green |

Each coin closes its switch to the common. The board pulls each input up and lights a green LED while a switch is closed. If a nickel counts but the dime and quarter don't, the plug is in backwards.

### J2: coin relay

| J2 pin | HD550002C wire | Does |
|---|---|---|
| 1 | green | coil A |
| 2 | red | not connected |
| 3 | white | coil B |

K1 picks which coil wire gets the high voltage (collect or return). If the coin flap goes the wrong way, swap it in the firmware ([step 6](#step-6-collect-vs-return)), not in the wiring.

## 5. Setting the voltage

Fit shunts only with the board **unplugged and C1 discharged**. A missing or loose shunt gives a lower voltage, never a higher one.

| Shunts fitted | HV (about) |
|---|---|
| none | **19 V** (as shipped; for 12-24 V coils) |
| J14 | 52 V |
| J14 + J9 | 60 V |
| J14 + J8 | 78 V |
| J14 + J8 + J9 | 85 V |
| J14 + J7 | **87 V** (the GTE / Quadrum phone) |
| J14 + J7 + J9 | 94 V |
| J14 + J7 + J8 | 112 V |
| J14 + J7 + J8 + J9 | 119 V, the maximum |

A **12-24 V coin relay must stay at 19 V (no J14).** High voltage burns its coil out.

## 6. Bring-up

The firmware's **Payphone** tab (Settings → Payphone) has a **Bring-up** pane that runs these steps as a checklist and marks each one pass or fail. **Bench test mode** (top of that pane) is on by default: the relay never fires by itself while it's on. Leave it on until step 7.

### Step 1: cable and I²C (no relay, no shunts)

1. No shunts, no relay on J2. The coin switch cable can be on J3.
2. Check the cable with a meter ([section 3](#3-the-cable-to-analog-redial)), then connect it.
3. Power the main board. **Nothing on the Coin Return board should get warm.**
4. In Settings: turn on the Payphone features, pick your phone on the **Phone type** card, and tick **"A Coin Return board (coins and relay) is installed"**.
5. The Bring-up pane shows **U1 and U4 answering**, and the 20 V rail at about **4.6-4.9 V** (both stages pass 5 V through while idle).

If U1 or U4 don't answer, check the cable, VIO (J1 pin 4) and GND (J1 pin 1). If they answer but the rail reads near 0 V, the 5 V wire (J1 pin 5) is open.

### Step 2: coin switches

Drop a coin of each kind, or close each switch by hand. Its LED lights, the Bring-up pane shows it, and the Log pane counts it. If a coin lands on the wrong input, two wires are swapped in the plug.

### Step 3: low voltage (still no shunts)

Press **"HV on for 10 s"**. The rail reads about **20 V** and HV about **19 V**; check both with a meter. If you have a 100 Ω 5 W resistor or a 12-24 V coil, put it on J2 pins 1 and 3 and press **Collect** and **Return**: the board should read a firing current.

### Step 4: high voltage, starting low

> From here on, C1 charges to a dangerous voltage. Don't touch the board or the relay wires while HV is on. After each test, wait for the red HV LED (D7) to go dark, then **measure C1** before you touch anything.

Unplug, fit **J14 + J9 (60 V)**, and connect the coin relay to J2. Power up, press **Collect**, and watch the coin flap. If it doesn't move all the way, unplug, discharge, and go up one row of the [voltage table](#5-setting-the-voltage). Stop at the first setting that moves the flap fully. **Never jump straight to 119 V.**

The HD550002C switches itself off once it operates: **drop a coin between tests** to reset the flap. A second fire in a row reads "no current (latched down?)", which is normal.

### Step 5: watch the current plot

After each Collect or Return, the Bring-up pane plots the coil current and HV through the pulse. A healthy fire rises over about 65 ms and is cut by the relay's own contact. If the current looks like a short (very high, very fast), the board drops FIRE early to protect itself: check the relay wiring.

### Step 6: collect vs return

**Collect** swings the flap to the **coin box**; **Return** to the **coin return chute**. If they're backwards, tick **"Collect and return are the wrong way round"** on the Coin Return board card.

### Step 7: a real call

Turn **Bench test mode off**. Lift the handset (the "please deposit" message plays), drop coins, make a call and hang up. The Log pane shows each coin, and each collect or return with its reason.

## 7. Once it works

- **Enclose it.** Mount the board in an insulated housing or on the [3D-printed bracket](https://github.com/InaccurateLabs/Coin-Return/blob/main/HB-1301-B_phone_board/README.md), and keep the relay wires out of reach while it's powered.
- **Troubleshooting:** see the [build guide's troubleshooting](build-coin-board.md#7-troubleshooting) for coins not counting, a flaky board (usually VIO or ground at a crimp), and a relay that doesn't move.
- **How it works:** the [board reference](hardware-coin-board.md) covers every connector, jumper and signal.
