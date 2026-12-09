# Ground-start signaling for the Coin Return board

**Status: planning only.** Nothing here is built or tested. This doc
captures the design intent so it can be picked up later.

---

## 1. What is ground start and why does it matter?

### Loop start (what the AG1171 does now)

Phone goes off-hook, closing the tip/ring loop. The AG1171 detects current
flow (SHK pin goes high) and the firmware provides dial tone. For incoming
calls, the AG1171 applies ringing; the phone answers by going off-hook.

The problem: **glare**. Both sides can seize the line at the same instant
(CO starts ringing while the phone goes off-hook for an outgoing call).
On a home phone this is rare and harmless. On a PBX trunk or payphone it
causes misrouted calls and confused coin mechanisms.

### Ground start

Each side signals on a **different wire**, so seizure is unambiguous:

| Direction | Who | Action | Other side detects |
|---|---|---|---|
| **Outgoing** (phone -> CO) | Phone grounds **RING** | Current flows: battery -> RING -> earth ground | CO sees RING current without TIP current = "station seizure" |
| **Incoming** (CO -> phone) | CO grounds **TIP** | TIP goes to ~0 V | Phone sees TIP ground = "incoming call", then CO rings |

After seizure is acknowledged, both sides close the loop and the call
proceeds as normal loop start.

### Why it matters for the payphone

Western Electric single-slot coin phones (1D, 2D, and the HD550002C
mechanism) use ground start. When the customer lifts the handset:

1. The phone grounds RING through the coin relay mechanism
2. The CO detects RING ground and connects the line
3. CO provides dial tone
4. The coin mechanism controls collect/refund based on CO signaling

If the payphone runs on a loop-start line, the RING-ground seizure may or
may not be detected correctly by the AG1171, because grounding one wire is
not the same as closing a balanced loop through both wires. Some setups
work by accident; others don't.

---

## 2. Hardware additions

Two things are needed on the coin board, plus an earth-ground connection.

### 2a. TIP ground switch (CO -> phone, incoming calls)

The CO must be able to ground the TIP lead to signal an incoming call
before applying ringing.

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
| Drive | MCP23008 GPIO -> NPN driver (same circuit as K1's Q2) + flyback diode | MCP23008 GPIO -> gate resistor; add a current-limit resistor in series with drain-to-GND path |
| Current | 20-30 mA through contacts (phone's TIP ground draw) | Same, plus Rds(on) drop |
| Galvanic isolation | Yes | No |
| Board area | Larger | Smaller (SOT-23 + 2 resistors) |

A relay is simpler and avoids any worry about MOSFET body-diode paths or
voltage spikes.

~~A second G6S-2 pole (K1) might work~~ — **no: K1 has no spare pole.**
Both K1 poles are used for polarity reversal (pole 1 switches COIL_A
between HV and RETURN; pole 2 switches COIL_B the opposite way). All
8 pins are committed. See [coin-board.md, Block B](coin-board.md#block-b-polarity-relay-and-the-coin-relay-connector).

**K2 (added in v2)** is the dedicated ground-start relay, driven by Q7
from U1 P7. Its pole 1 contacts come out on **J15**.

#### J15 terminal block (v2 schematic)

J15 is a 3-pin screw terminal for TIP, earth ground, and RING:

Standard telephone pair-1 colors: **TIP = green**, **RING = red**.

| J15 pin | Schematic net | Relay contact | Wire to | Color |
|---|---|---|---|---|
| 1 | **Tip** | K2 COM | **TIP** (from AG1171 / phone line) | **green** |
| 2 | **GS_NO** | K2 NO | **Earth ground** (board GND or chassis ground lug) | — |
| 3 | **Ring** | *(not through K2)* | **RING** (from AG1171 / phone line) | **red** |

- K2 NC is unused (no_connect). K2 pole 2 is unused.
- When the firmware raises GS (P7 high → Q7 on → K2 energizes), COM closes
  to NO and TIP is grounded — signaling the payphone that an incoming call
  is arriving.
- J15 pin 3 (Ring) is a convenience terminal: it puts RING on a net that
  the LM393 comparator and ADS1115 can sense for outgoing ground-start
  detection.

### 2b. RING ground detector (phone -> CO, outgoing calls)

Detect when the payphone grounds RING to seize the line (coin deposit on a
3-slot or coin-first phone closes contacts that ground RING).

**Primary: LM393 comparator (U6, SOIC-8, LCSC C7955, JLCPCB Basic).**

The RING voltage is negative in idle (-24 V to -48 V from the AG1171
battery), so a pull-up divider biases the sense point into a positive range
the LM393 can read:

```
Ring (J15-3) ---[R54 470k]---+---[R55 10k]--- VIO (3.3 V)
                              |
                              +--- U6A pin 3 (IN+, non-inverting)
                              |
                              +---[C31 100nF]--- GND   (noise filter)
                              |
                              +--- (also to ADS1115 AIN3 via J13 for analog backup)

VIO ---[R56 2.2k]---+--- U6A pin 2 (IN-, inverting)   threshold ~2.7 V
                     |
                 [R57 10k]
                     |
                    GND

U6A pin 1 (OUT, open collector) ---+---[R58 10k]--- VIO   (pull-up)
                                   |
                                   +--- RING_DET   (to J16 header or ESP32 GPIO)

U6 pin 8 (V+) = VIO,  pin 4 (V-) = GND,  [C32 100nF] bypass VIO to GND.
U6B: tie pins 5 and 6 to GND, leave pin 7 (output) floating.
```

| State | RING voltage | Sense point (R54/R55) | LM393 output (RING_DET) |
|---|---|---|---|
| Idle (battery) | -24 to -48 V | ~1.5 to 2.5 V (below 2.7 V threshold) | **LOW** |
| RING grounded (seizure) | ~0 V | ~3.2 V (above threshold) | **HIGH** |

The LM393's open-collector output with the 10 k pull-up gives a clean
digital signal. The firmware watches RING_DET: a rising edge means the
phone has grounded RING (coin deposit → ground-start seizure → provide
dial tone).

**Backup: ADS1115 AIN3.** The same R54/R55 divider point feeds AIN3
through J13 (with the existing R52 10 k / C25 100 nF filter). The firmware
can read the actual RING voltage for diagnostics, measure ground-start
duration, or use the ADC as the sole detector if the LM393 is not
populated. If the ADS1115 module is removed to save cost, the LM393
handles detection on its own.

- **Distinguish from normal off-hook:** RING ground = RING near 0 V but
  SHK still low (no loop current). Normal off-hook = SHK high (loop
  current through both wires). Firmware checks both.

### 2c. Earth ground connection

Ground start requires an **earth ground** reference. The phone's chassis
(metal housing on WE payphones) connects to building ground. The CO has
its own ground.

In the Analog Redial setup, the phone and board share the same ground
(through the 5 V power supply), so "grounding RING" means connecting RING
to the board's GND. This **simplifies** the detection — no ground
potential difference to worry about.

**Requirement:** the payphone's earth-ground terminal must connect to the
coin board's GND. Add a screw terminal or spade lug pad near J2/J3 for
this wire. On a WE payphone, the ground lug is inside the housing.

---

## 3. Bill of materials impact (v2)

| Ref | Part | Purpose | LCSC | Basic/Ext | Est. cost |
|---|---|---|---|---|---|
| K2 | G6S-2 relay, 5 V DPDT | TIP ground switch | — | hand solder | ~$1.50 |
| Q7 | MMBT3904, SOT-23 | relay driver | C20526 | Basic | $0.02 |
| D20 | 1N4148W, SOD-123 | flyback diode | C81598 | Basic | $0.02 |
| D21 | green LED, 0805 | GS indicator | C2297 | Basic | $0.03 |
| **U6** | **LM393, SOIC-8** | **RING comparator** | **C7955** | **Basic** | **$0.08** |
| R54 | 470 k, 0805 | RING divider top | C17470 | Basic | $0.01 |
| R55 | 10 k, 0805 | RING divider pull-up to VIO | C17414 | Basic | $0.01 |
| R56 | 2.2 k, 0805 | threshold top | C17520 | Basic | $0.01 |
| R57 | 10 k, 0805 | threshold bottom | C17414 | Basic | $0.01 |
| R58 | 10 k, 0805 | output pull-up | C17414 | Basic | $0.01 |
| C31 | 100 nF, 0805 | sense-point filter | C28233 | Basic | $0.01 |
| C32 | 100 nF, 0805 | U6 bypass | C28233 | Basic | $0.01 |
| J15 | 3-pin screw terminal, 5.08 mm | TIP / GND / RING | — | hand solder | $0.15 |
| **Total** | | | | | **~$1.90** |

U1 P7 drives K2 (via Q7). All new parts except K2 and J15 are JLCPCB Basic —
no additional extended-part fee. The ADS1115 AIN3 provides analog backup
for RING sensing but is optional.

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

The ground-start seizure event is when the firmware should start listening
for coin switch closures (Nickel, Dime, Quarter inputs). The sequence:

1. Customer lifts handset -> phone grounds RING (ground-start seizure)
2. Firmware detects seizure, plays "deposit coin" prompt or dial tone
3. Customer deposits coin -> coin switch closure detected on MCP23008 GPIO
4. Firmware plays dial tone (or second dial tone, depending on mode)
5. Customer dials -> DTMF or pulse dialing proceeds normally

---

## 5. PCB layout notes

- **TIP ground switch** near the TIP trace from J2/J3 to the AG1171.
  If using K1's spare pole, just route K1's second pole contacts.
- **RING sense divider** near the RING trace, short run to ADS1115 AIN
  input. Keep the high-impedance divider output away from switching noise
  (L2, Qa, D2).
- **Earth ground pad** near J2/J3, on the board edge for easy wire access.
- All new parts are low-voltage, low-current. No HV clearance needed
  beyond what's already required for the AG1171 tip/ring traces.

---

## 6. Open questions

- [x] ~~Does K1's spare DPDT pole have enough contact rating for TIP ground?~~
  **No — K1 has no spare pole.** Both poles are used for polarity reversal
  (see [coin-board.md, Block B](coin-board.md#block-b-polarity-relay-and-the-coin-relay-connector)).
  K2 (added in v2) is the dedicated ground-start relay instead.
- [ ] Which ADS1115 channel is free for RING sensing? Check current
  allocation (AIN0 = HV monitor, AIN1 = 20 V monitor, AIN2 = ISENSE,
  AIN3 = spare?).
- [ ] Does the AG1171 behave correctly when TIP is externally grounded
  (incoming call signaling)? It may see a fault condition. Test on bench.
- [ ] Can the existing SHK detection reliably distinguish "RING grounded"
  from "loop closed"? If not, the ADC reading is the discriminator.
- [ ] Polling rate: is ~50 ms (ADS1115 at 128 SPS cycling 4 channels) fast
  enough to catch a RING ground event? Phone holds RING ground for
  several hundred ms, so probably yes.
- [ ] Payphone-specific: does the WE 1D/2D coin mechanism expect a
  specific timing on TIP ground before ringing? Check the BSP
  (Bell System Practice) documents.

---

## 7. Scope

**Add to the Coin Return board only.** The main Analog Redial board
(home phones) does not need ground start — residential phones are all
loop start. Implement as a per-line firmware config so it can be toggled
without a hardware change (the hardware just needs to be present on the
board).
