# Ground-start signaling for the Coin Return board

**Status:** ground start is an option on **Coin Return v2**, the next version, which isn't built yet. **v1 doesn't have it** and works with loop-start phones only. There is no firmware for it yet: sections 4 and later are the firmware plan. A loop-start phone needs none of this.

---

## 1. What is ground start and why does it matter?

### Loop start (what the AG1171 does now)

Phone goes off-hook, closing the tip/ring loop. The AG1171 detects current flow (SHK pin goes high) and the firmware provides dial tone. For incoming calls, the AG1171 applies ringing; the phone answers by going off-hook.

The problem: **glare**. Both sides can seize the line at the same instant (CO starts ringing while the phone goes off-hook for an outgoing call). On a home phone this is rare and harmless. On a PBX trunk or payphone it causes misrouted calls and confused coin mechanisms.

### Ground start

Each side signals on a **different wire**, so seizure is unambiguous:

| Direction | Who | Action | Other side detects |
|---|---|---|---|
| **Outgoing** (phone -> CO) | Phone grounds **RING** | Current flows: battery -> RING -> earth ground | CO sees RING current without TIP current = "station seizure" |
| **Incoming** (CO -> phone) | CO grounds **TIP** | TIP goes to ~0 V | Phone sees TIP ground = "incoming call", then CO rings |

After seizure is acknowledged, both sides close the loop and the call proceeds as normal loop start.

### Why it matters for the payphone

Western Electric single-slot coin phones (1D, 2D, and the HD550002C mechanism) use ground start. When the customer lifts the handset:

1. The phone grounds RING through the coin relay mechanism
2. The CO detects RING ground and connects the line
3. CO provides dial tone
4. The coin mechanism controls collect/refund based on CO signaling

If the payphone runs on a loop-start line, the RING-ground seizure may or may not be detected correctly by the AG1171, because grounding one wire is not the same as closing a balanced loop through both wires. Some setups work by accident; others don't.

---

## 2. Hardware additions

Two things are needed on the Coin Return board, plus an earth-ground connection.

### 2a. TIP ground switch (CO -> phone, incoming calls)

The CO must be able to ground the TIP lead to signal an incoming call before applying ringing.

```
TIP (from AG1171) ----+---- to phone
                      |
                  K_tip (relay or MOSFET)
                      |
                     GND
```

**Options:**

| | Relay | MOSFET |
|---|---|---|
| Part | SPST, 5 V coil, >= 60 V contacts (e.g. G6K-2F, one pole) | N-channel, >= 60 V Vds, SOT-23 (e.g. BSS138 or AO3400A) |
| Drive | TCA9534A (U1) pin -> NPN driver (same circuit as K1's Q2) + flyback diode | TCA9534A (U1) pin -> gate resistor; add a current-limit resistor in series with drain-to-GND path |
| Current | 20-30 mA through contacts (phone's TIP ground draw) | Same, plus Rds(on) drop |
| Galvanic isolation | Yes | No |
| Board area | Larger | Smaller (SOT-23 + 2 resistors) |

A relay is simpler and avoids any worry about MOSFET body-diode paths or voltage spikes.

~~A second G6S-2 pole (K1) might work~~ — **no: K1 has no spare pole.** Both K1 poles are used for polarity reversal (pole 1 switches COIL_A between HV and RETURN; pole 2 switches COIL_B the opposite way). All 8 pins are committed. See [coin-board.md, Block B](coin-board.md#block-b-polarity-relay-and-the-coin-relay-connector).

**K2 (added in v2)** is the dedicated ground-start relay, driven by Q7 from U1 P7. Its pole 1 contacts come out on **J15**.

#### J15 terminal block (v2)

J15 is a 3-pin screw terminal, wired in parallel with the line between [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) and the phone. Standard pair-1 colors: **TIP = green**, **RING = red**.

| J15 pin | Net | Wire to |
|---|---|---|
| 1 | **Tip** (K2 COM) | the line's TIP (green) |
| 2 | **GND** (K2 NO, board ground) | the payphone's ground wire |
| 3 | **Ring** (to the detector, not through K2) | the line's RING (red) |

- K2's NO contact is on board GND, so K2 grounds Tip with no extra wiring, and the phone's ground wire lands on the same pin. K2's NC and its second pole are unused.
- When the firmware raises GS (P7 high: Q7 on, K2 energized, D21 lit), Tip is grounded.

### 2b. RING ground detector (phone -> CO, outgoing calls)

Detects the payphone grounding RING to seize the line. The board has both detectors, from one divider: an LM393 comparator (works without the ADS1115) and the ADS1115's AIN3 (reads the voltage).

```
 Ring (J15-3) --[R63 1M 1206]--+--[R64 1M 1206]--+-- RING_SNS --+-- U6A pin 2 (IN-)
                           RING_MID              |              +--[R52 10k]-- AIN3 (C25 100nF)
                                          R65 100k to VIO
                                          R66 33k to GND
                                          C31 100nF to GND

 VIO --[R67 150k]--+--[R68 33k]-- GND
                   +-- U6A pin 3 (IN+), threshold
                   +--[R69 1M]-- U6A pin 1 (hysteresis)

 U6A pin 1 (open collector) = RING_DET: R70 10k to VIO, D22 + R71 1.5k from VIO (lit when low),
 J16 pin 3. J16: shunt 1-2 = coin 4 on U1 P0, 2-3 = RING_DET on U1 P0 (R72 100k holds P0 high).
 U6B: inputs (5, 6) to GND, output (7) open. U6 V+ = VIO, C32 100nF.
```

The comparator's inputs have to stay inside its common-mode range, about 0 to VIO − 1.5 V (1.8 V at 3.3 V), so the divider puts RING_SNS between about 0.2 V and 0.8 V:

| Ring (to GND) | RING_SNS / AIN3 | RING_DET, D22 |
|---|---|---|
| not connected | 0.82 V | low, on |
| 0 V (grounded) | 0.81 V | low, on |
| about −12 V | 0.67 V | trips low as Ring rises past here |
| about −19 V | 0.58 V | releases high as Ring falls past here |
| −24 V | 0.51 V | high, off |
| −48 V | 0.22 V | high, off |
| −72 V | about −0.07 V | high, off |

- RING_DET is **active low**, like the coin inputs, so with no comparator fitted, or no shunt on J16, P0 idles high.
- The 2 MΩ (two 1206 resistors, about half the line voltage each) loads the line by about 25 µA at −48 V.
- An unconnected Ring reads the same as a grounded one: with the divider's 2 MΩ, there's no current to tell them apart. A board that doesn't use ground start shows D22 lit.
- Ringing, and reversed line polarity, also move Ring past the threshold. The firmware must ignore RING_DET while ringing or reversed, and check SHK: Ring grounded with no loop current is a seizure, and loop current is a normal off-hook.
- The detector needs the line's idle Ring to be below about −20 V: measure the AG1171's idle Ring against GND on the bench.

### 2c. Earth ground connection

Ground start requires an **earth ground** reference. The phone's chassis (metal housing on WE payphones) connects to building ground. The CO has its own ground.

In the Analog Redial setup, the phone and board share the same ground (through the 5 V power supply), so "grounding RING" means connecting RING to the board's GND. The payphone's ground wire goes to **J15 pin 2**.

---

## 3. Parts (v2)

| Ref | Part | Purpose | LCSC |
|---|---|---|---|
| K2 | Panasonic TX2-5V (G6S-2 footprint), 5 V DPDT | Tip ground switch | hand solder |
| Q7 | MMBT3904, SOT-23 | relay driver | C20526 |
| D20 | 1N4148W, SOD-123 | flyback diode | C81598 |
| D21, D22 | green LED, 0805 | K2 on, Ring grounded | C2297 |
| R60, R61, R62 | 1k, 100k, 1.5k | K2 driver | Basic |
| U6 | LM393DR2G, SOIC-8 | Ring comparator | C7955 (Basic) |
| R63, R64 | 1M, 1206 | Ring divider | C17927 |
| R65, R72 | 100k, 0805 | divider offset; P0 pull-up | C149504 |
| R66, R68 | 33k, 0805 | divider, threshold | C17633 |
| R67 | 150k, 0805 | threshold | C17470 |
| R69 | 1M, 0805 | hysteresis | C17514 |
| R70 | 10k, 0805 | RING_DET pull-up | C17414 |
| R71 | 1.5k, 0805 | D22 | C4310 |
| C31, C32 | 100nF, 0805 | RING_SNS filter, U6 bypass | C28233 |
| J15 | 3-pin screw terminal, 5.08 mm | Tip / GND / Ring | hand solder |
| J16 | 1 x 3 pin header + shunt | P0 select | hand solder |

U6 is a JLCPCB Basic part, so the detector adds no Extended-part fee.

---

## 4. Firmware changes

### New config option

Settings -> Hardware -> Line mode: **Loop start** (default) | **Ground start**

### New telephony FSM states

| State | Entry condition | Action | Exit |
|---|---|---|---|
| **RING_GROUND_DETECTED** | RING voltage near 0 V AND SHK low (no loop) | Phone seized line via ground start; provide dial tone | Phone closes loop (SHK high) -> CONNECTED |
| **TIP_GROUND_APPLIED** | Incoming call, ground-start mode | Close TIP ground switch, then apply ringing via AG1171 RM pin | Phone answers (SHK high) -> release TIP ground -> CONNECTED |

### Detection logic (outgoing call, phone -> CO)

```
Every ~50 ms (ADS1115 poll or comparator interrupt):
    if line_mode == GROUND_START:
        ring_voltage = read_ring_adc()
        shk = read_shk_pin()

        if ring_voltage > RING_GROUND_THRESHOLD and shk == LOW:
            # RING grounded, no loop current = station seizure
            start_dial_tone()
            state = RING_GROUND_DETECTED

        # Once in RING_GROUND_DETECTED, wait for loop closure:
        if state == RING_GROUND_DETECTED and shk == HIGH:
            # Phone closed the loop, normal call now
            state = CONNECTED
```

### Incoming call sequence (CO -> phone)

```
1. Close TIP ground switch (K_tip or MOSFET)
2. Wait ~200 ms for phone to detect TIP ground
3. Apply ringing (AG1171 RM pin)
4. On answer (SHK goes high):
   a. Stop ringing
   b. Open TIP ground switch
   c. Connect audio path
```

### Interaction with coin mechanism

The ground-start seizure event is when the firmware should start listening for coin switch closures (Nickel, Dime, Quarter inputs). The sequence:

1. Customer lifts handset -> phone grounds RING (ground-start seizure)
2. Firmware detects seizure, plays "deposit coin" prompt or dial tone
3. Customer deposits coin -> coin switch closure detected on TCA9534A (U1) pin
4. Firmware plays dial tone (or second dial tone, depending on mode)
5. Customer dials -> DTMF or pulse dialing proceeds normally

---

## 5. PCB layout notes

- **TIP ground switch** near the TIP trace from J2/J3 to the AG1171. If using K1's spare pole, just route K1's second pole contacts.
- **RING sense divider** near the RING trace, short run to ADS1115 AIN input. Keep the high-impedance divider output away from switching noise (L2, Qa, D2).
- **Earth ground pad** near J2/J3, on the board edge for easy wire access.
- All new parts are low-voltage, low-current. No HV clearance needed beyond what's already required for the AG1171 tip/ring traces.

---

## 6. Open questions

- [x] ~~Does K1's spare DPDT pole have enough contact rating for TIP ground?~~ **No — K1 has no spare pole.** Both poles are used for polarity reversal (see [coin-board.md, Block B](coin-board.md#block-b-polarity-relay-and-the-coin-relay-connector)). K2 (added in v2) is the dedicated ground-start relay instead.
- [x] ~~Which ADS1115 channel is free for RING sensing?~~ AIN3 (J13 removed on v2).
- [ ] Does the AG1171 behave correctly when TIP is externally grounded (incoming call signaling)? It may see a fault condition. Test on bench.
- [ ] Can the existing SHK detection reliably distinguish "RING grounded" from "loop closed"? If not, the ADC reading is the discriminator.
- [ ] Polling rate: is ~50 ms (ADS1115 at 128 SPS cycling 4 channels) fast enough to catch a RING ground event? Phone holds RING ground for several hundred ms, so probably yes.
- [ ] Payphone-specific: does the WE 1D/2D coin mechanism expect a specific timing on TIP ground before ringing? Check the BSP (Bell System Practice) documents.

---

## 7. Scope

**Add to the Coin Return board only.** The main Analog Redial board (home phones) does not need ground start — residential phones are all loop start. Implement as a per-line firmware config so it can be toggled without a hardware change (the hardware just needs to be present on the board).
