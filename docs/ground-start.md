[Coin Return](../README.md) · [Phones & relays](phones.md) · [v1 reference](hardware-coin-board.md) · [Build v1](build-coin-board.md) · [Assembled v1](coin-board-v1-assembled.md) · [v2 reference](hardware-coin-board-v2.md) · [Build v2](build-coin-board-v2.md) · [Firmware](payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Ground start

> **Status:** an option on **Coin Return v2**, the next version, which isn't built yet. **v1 doesn't have it.** There is no firmware for it yet either: section 4 is the plan. A loop-start phone needs none of this.

## 1. What is ground start and why does it matter?

### Loop start (what the AG1171 does now)

Phone goes off-hook, closing the tip/ring loop. The AG1171 detects current flow (SHK pin goes high) and the firmware provides dial tone. For incoming calls, the AG1171 applies ringing; the phone answers by going off-hook.

The problem: **glare**. Both sides can seize the line at the same instant (exchange starts ringing while the phone goes off-hook for an outgoing call). On a home phone this is rare and harmless. On a PBX trunk or payphone it causes misrouted calls and confused coin mechanisms.

### Ground start

Each side signals on a **different wire**, so seizure is unambiguous:

| Direction | Who | Action | Other side detects |
|---|---|---|---|
| **Outgoing** (phone -> exchange) | Phone grounds **RING** | Current flows: battery -> RING -> earth ground | Exchange sees RING current without TIP current = "station seizure" |
| **Incoming** (exchange -> phone) | Exchange grounds **TIP** | TIP goes to ~0 V | Phone sees TIP ground = "incoming call", then exchange rings |

After seizure is acknowledged, both sides close the loop and the call proceeds as normal loop start.

### Why it matters for the payphone

**Coin-first** phones need it: the ones whose card says to deposit a coin before listening for dial tone. When the first coin lands in the hopper, the phone grounds RING through its coin mechanism. The exchange sees that and turns on dial tone.

**Dial-tone-first** phones don't: lifting the handset closes the loop, as on a home phone. That includes the GTE / Quadrum phone that v1 runs. On a Western Electric board name, the letter tells which it is (A coin first, C either, D dial tone first: see [Phones & relays](phones.md#payphone-types)).

On a loop-start line, a coin-first phone may or may not get dial tone, because grounding one wire isn't the same as closing the loop through both. Some work by accident; others don't.

---

## 2. The hardware on v2

Two circuits on the Coin Return board, plus a ground connection. The main Analog Redial board needs no change.

### 2a. Grounding TIP (incoming calls)

The exchange grounds TIP to announce a call before it rings. On v2, relay **K2** does that, driven by Q7 from U1's P7. Its pole 1 contacts come out on **J15**. (K1 can't be used: both of its poles switch the coin relay's polarity.)

**J15** is a 3-pin screw terminal, wired in parallel with the line between [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) and the phone. Standard pair-1 colors: **TIP = green**, **RING = red**.

| J15 pin | Net | Wire to |
|---|---|---|
| 1 | **Tip** (K2 COM) | the line's TIP (green) |
| 2 | **GND** (K2 NO, board ground) | the payphone's ground wire |
| 3 | **Ring** (to the detector, not through K2) | the line's RING (red) |

- K2's NO contact is on board GND, so K2 grounds Tip with no extra wiring, and the phone's ground wire lands on the same pin. K2's NC and its second pole are unused.
- When the firmware raises GS (P7 high: Q7 on, K2 energized, D21 lit), Tip is grounded.

### 2b. Sensing a grounded RING (outgoing calls)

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

### 2c. The ground connection

On a real line, ground start works against **earth ground**: the exchange has its own, and the phone's housing is wired to the building's. With Analog Redial, the phone and the board share the board's ground instead, so "grounding RING" means connecting RING to the board's GND. The payphone's ground wire goes to **J15 pin 2**.

---

## 3. Parts (v2)

| Ref | Part | Purpose | LCSC |
|---|---|---|---|
| K2 | Panasonic TX2-5V (G6S-2 footprint), 5 V DPDT | Tip ground switch | placed by JLCPCB |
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

## 4. Firmware plan

### New config option

Settings -> Hardware -> Line mode: **Loop start** (default) | **Ground start**

### New telephony FSM states

| State | Entry condition | Action | Exit |
|---|---|---|---|
| **RING_GROUND_DETECTED** | RING voltage near 0 V AND SHK low (no loop) | Phone seized line via ground start; provide dial tone | Phone closes loop (SHK high) -> CONNECTED |
| **TIP_GROUND_APPLIED** | Incoming call, ground-start mode | Close TIP ground switch, then apply ringing via AG1171 RM pin | Phone answers (SHK high) -> release TIP ground -> CONNECTED |

### Detection logic (outgoing call, phone -> exchange)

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

### Incoming call sequence (exchange -> phone)

```
1. Close the TIP ground switch (K2)
2. Wait ~200 ms for phone to detect TIP ground
3. Apply ringing (AG1171 RM pin)
4. On answer (SHK goes high):
   a. Stop ringing
   b. Open TIP ground switch
   c. Connect audio path
```

### Interaction with coin mechanism

The expected sequence on a coin-first phone **[verify]**:

1. The caller lifts the handset and drops a coin: its coin switch closes, and U1 sees it
2. The coin reaches the hopper, and the phone grounds RING (the ground-start seizure)
3. The firmware detects the seizure and plays dial tone
4. The caller dials as normal

---

## 5. Open questions

- [ ] Does the AG1171 behave correctly when TIP is externally grounded (incoming call signaling)? It may see a fault condition. Test on bench.
- [ ] Can the existing SHK detection reliably distinguish "RING grounded" from "loop closed"? If not, the ADC reading is the discriminator.
- [ ] Polling rate: is ~50 ms (ADS1115 at 128 SPS cycling 4 channels) fast enough to catch a RING ground event? Phone holds RING ground for several hundred ms, so probably yes.
- [ ] Payphone-specific: does a coin-first Western Electric phone expect a specific timing on TIP ground before ringing? Check the BSP (Bell System Practice) documents.
