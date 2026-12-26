[Coin Return](../README.md) · [Phones & relays](phones.md) · [v1 reference](hardware-coin-board.md) · [Build v1](build-coin-board.md) · [Assembled v1](coin-board-v1-assembled.md) · [v2 reference](hardware-coin-board-v2.md) · [Build v2](build-coin-board-v2.md) · [Firmware](payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Payphone types: how each one signals its coins

Background on the generations of payphone, how each reports a coin and works its coin relay, and what the firmware's "Collect and return method" setting does. For which phones have been tried and their measured settings, see [Phones & relays](phones.md).

**[verify]** marks anything not confirmed on a real phone. Tried so far: a GTE / Quadrum with Coin Return v1 (collect and return work), and a Western Electric 3-slot (coins counted by their bell and gong). Green box tones and coin tones have not been tried with a real phone.

## 1. Quick reference

| Phone type | Era | Coin detection | Collect / return | Line seizure | What you need |
|---|---|---|---|---|---|
| **Three-slot** (WE 233G, 234G) | 1920s-1960s | A bell and a gong (no tones), heard on the line | Coin relay run by DC on the line (about ±110 V, polarity = collect or return) **[verify]** | Coin-first: ground start. Dial-tone-first: loop start | Tip/ring from Analog Redial works as a rotary phone. Coins are counted by their bell and gong, through the phone's own pickup (works on one 233). Collect and return need the Coin Return board (untried). |
| **Single-slot, tone** (WE 1C early) | 1970s-1980s | Totalizer sends coin tones | **Green box tones** | Coin-first: ground start **[verify]** | Tip/ring from Analog Redial, if the totalizer and its tone decoder work **[verify]**. |
| **Single-slot, ACTS** (WE 1D, 1D2) | 1980s-2000s | Totalizer sends coin tones **[verify]** | **DC voltage** (+/-130 V polarity reversal) via ACTS | Dial-tone-first (1D): loop start **[verify]** | Coin Return board for collect/return. Coin tones may still work for detection if the totalizer is intact. |
| **COCOT** (Protel, Elcotel, Palco...) | 1980s-2000s | Microprocessor, proprietary | Proprietary protocol | Varies | **Not compatible while its controller is fitted.** If the phone says each coin's value as it drops ("5 cents"), its controller and electronic coin validator handle the coins and relay, and Analog Redial can't (tried: Protel 7000, [Protel 7000 page](protel-7000.md)). Bypass the controller: coin parts to the Coin Return board, keypad/hookswitch/handset to a keypad adapter. |
| **Decorator / converted** | Any | None (mechanism removed) | None needed | Loop start | Just tip/ring. It works like a regular phone. |

---

## 2. Phone types in detail

### 2a. Three-slot phones (the "classic" payphone)

Western Electric 233G, 234G, and similar. Three separate coin slots at the top (nickel, dime, quarter). There is no totalizer and no tones: each coin strikes a bell or a gong as it falls, and the operator heard the sound over the line:

- **Coin signals:** one ding for a nickel, two dings for a dime, a gong for a quarter. The firmware listens for them (`coin_bell.c`; Settings → Payphone, phone type **Western Electric 3-slot**, **Its own bell and gong**), and this works on the one 233 tried: 16 of 16 coins on the last test, with pennies ignored. Leave about two seconds between coins. It needs the phone's own pickup connected, which many conversions left out: see [the 3-slot wiring notes](../Western_Electric_3-slot/WIRING.md#coin-sound-pickup).

- **Collect / return:** The coins wait in a hopper. Its coin relay is run by DC from the exchange, about ±110 V on tip and ring together against ground; the polarity decides collect (coins drop into the vault) or return (coins come back) **[verify]**. The phone doesn't respond to green box tones. The Coin Return board may drive the relay with its wires moved to J2 (untried).

- **Line seizure:** Depends on the phone. A **coin-first** phone (its card says to deposit a coin before listening for dial tone) asks for dial tone with a ground start once a coin is in. See [ground start](ground-start.md): an option on Coin Return v2, no firmware yet. A phone converted to **dial-tone-first**, or with its coin parts removed, is plain loop start.

**What you need:** Tip and ring from the AG1171. Lifting the handset and dialling (rotary) work like any phone if it's dial-tone-first. Coin counting needs only the phone's own pickup, connected. Collect and return need the Coin Return board, untried.

**Common issues:** Salvaged three-slot phones are old. Hoppers, relays and coin chutes may be worn, corroded, or missing parts, and many were converted or stripped over the years.

### 2b. Single-slot phones, tone era

Western Electric 1C (early versions) and similar single-slot predecessors to the ACTS phones. One coin slot accepts all denominations. Still has a totalizer with coin tones and a green-box tone decoder.

Green box tones should fire its relay if the totalizer and its tone decoder are intact **[verify]**.

### 2c. Single-slot phones, ACTS era

Western Electric 1D, 1D2, and the AT&T/Lucent successors. The phone most people think of as "a payphone." Single coin slot and a high-voltage coin relay.

These were designed for **ACTS** (Automated Coin Toll System), which controlled the coin relay by **DC voltage polarity reversal** (about +130 V to collect, -130 V to return), not by tones. The Coin Return board generates this voltage.

**Do they also respond to green box tones?** The 1D-series phones still have a totalizer that sends coin tones (1700+2200 Hz) when coins drop, and the ACTS system listened for those tones to count the deposit. Whether the totalizer also has a tone decoder for the 2200+2600 Hz collect/return signal depends on the specific phone and vintage: some do (for backward compatibility with operator-controlled toll positions), some don't. **[verify on the bench]**

**What you need:**

- **Coin detection:** The firmware's coin tone detector works if the totalizer still sends tones. The Coin Return board's physical coin switches are the alternative (more reliable, works even if the totalizer is dead).

- **Collect / return:** The Coin Return board, with its HV boost converter and polarity relay. Set the firmware to "Coin Return board" or "Both" (tries green box tones too, in case the phone responds).

- **Line seizure:** the D in 1D means dial tone first, so a plain loop-start line should do **[verify]**. A coin-first phone (1A, some 1C) needs [ground start](ground-start.md).

### 2d. COCOT (Customer-Owned Coin-Operated Telephone)

Protel, Elcotel, Palco, Quadax, and other privately owned payphones from the deregulation era (~1984 onward). These have a microprocessor inside the phone that handles coin counting, call timing, and rate tables. They talk to a central server over the phone line using proprietary modem protocols.

**Not compatible with green box tones or the Coin Return board** without significant modification. The phone's controller won't fire the relay in response to external signals: it makes its own decisions.

To use a COCOT with Analog Redial:
- Bypass or remove the phone's controller board
- Wire the coin switches and relay directly (the Coin Return board can drive them)
- Or just use it as a decorator phone (no coin control)

### 2e. Decorator / converted phones

A regular telephone handset in a payphone housing, or a payphone with the coin mechanism removed. No totalizer, no coin relay, no coin slots (or the slots are blocked).

Works as a regular phone on Analog Redial: just tip and ring, loop start. No payphone features needed in the firmware.

---

## 3. Green box tones: specification

The "green box" is the exchange-to-phone coin control signal used by the Bell System from the 1950s through the ACTS transition. The name comes from the phreaking community (it was the color of the device that could generate these tones).

### Frequencies

**2200 Hz + 2600 Hz**, equal amplitude, sent simultaneously.

These are the same frequencies used for MF (multi-frequency) in-band trunk signaling (SF, single-frequency 2600 Hz, and the 2200+2600 Hz "coin control" pair). On a real toll network, these would be filtered out before reaching the subscriber. On Analog Redial's direct tip/ring connection, they go straight to the phone.

### Burst patterns

| Action | Bursts | Timing |
|---|---|---|
| **Collect** | 1 | One burst, ~700 ms |
| **Return** | 2 | Two bursts, ~700 ms each, ~200 ms gap |
| **Ringback** | 3 | Three bursts, ~700 ms each, ~200 ms gaps |

**[verify]** The exact timing varies by source (500-1000 ms bursts, 150-300 ms gaps are all cited). The firmware defaults to 700 ms on / 200 ms off, which matches the most common references. If a phone's totalizer doesn't respond, try shorter bursts (some decoders are tuned to ~500 ms) or check the amplitude.

### Amplitude

The firmware sends the tones at 0.8 of full scale (same ballpark as DTMF). This should be well above the totalizer's detection threshold. If the phone doesn't respond, the tone level can be checked at the phone's terminals with an oscilloscope or audio analyzer.

---

## 4. Firmware settings

### Collect and return method (Settings -> Payphone)

| Setting | What it does | Hardware needed |
|---|---|---|
| **None** | Coins are counted and logged but not collected or returned. | Nothing beyond tip/ring. |
| **Green box tones** | Sends 2200+2600 Hz tone bursts down the phone line. | Tip/ring only. Phone must have a working totalizer with tone decoder. |
| **Coin Return board** | The Coin Return board fires the relay electrically over I2C. | Coin Return board connected to J11. |
| **Both** | Sends green box tones AND fires the Coin Return board relay. | Coin Return board + tip/ring. |

**Default: None.** Change it after confirming which method your phone responds to.

### When tones are sent

- **Collect:** When a call placed from the payphone is answered (the coins drop into the vault). One burst.
- **Return:** When the handset goes down without a completed call (the coins come back). Two bursts.

The tones play on the phone's line. During a live call (collect on answer), the caller hears a brief interruption (~0.7 s of silence while the tones play). In the real Bell System, the ACTS equipment had a separate signaling path; Analog Redial shares the audio channel, so the interruption is unavoidable. For most calls it's barely noticeable.

### Coin detection

Independent of the collect/return method:

- **Coin bells** (3-slot phones): The firmware listens for the phone's bell and gong. No Coin Return board needed.
- **Coin tones** (1700+2200 Hz): The firmware listens for them on the line. Works if the phone's totalizer sends tones when a coin drops.
- **Coin switches** (via Coin Return board): Physical microswitches in the phone, read by the Coin Return board's I/O expander. Works regardless of the totalizer.
- **Simulated** (web UI): The "simulate a coin" buttons for testing.

Both coin tones and coin switches can be active at the same time (on different lines, or as redundant sources).

---

## 5. Choosing the right setup

### "I have a Western Electric three-slot phone (233G, 234G)"

1. Connect tip and ring from the AG1171 to the phone's line terminals.
2. Lift the handset. Dial tone: the phone is loop start (dial-tone-first or stripped), and rotary dialling works like any phone. No dial tone, and the card says to deposit a coin first: it's coin-first and needs a ground start ([ground start](ground-start.md): Coin Return v2, no firmware yet).
3. Coins ring a bell and a gong instead of sending tones. Pick **Its own bell and gong** as the phone type, drop a few of each coin and watch the Log pane before turning on Coin required.
4. Collect/return: don't use **Green box tones**, the phone ignores them. Its coin relay needs DC on the line; try the Coin Return board with the relay's wires on J2 (untried, check the relay's voltage and polarity first).

### "I have a Western Electric single-slot phone (1D, 1D2)"

1. Connect tip and ring. Try green box tones first (free, no extra hardware).
2. If the phone responds to green box tones: done, use **Green box tones**.
3. If not: install the Coin Return board, set to **Coin Return board** or **Both**.
4. For coin detection: enable coin tones. If the totalizer doesn't send them, the Coin Return board's switches are the fallback.
5. Lift the handset. Dial tone: it's dial-tone-first and needs nothing more. If the card says to deposit a coin first, it needs [ground start](ground-start.md) (Coin Return v2, no firmware yet).

### "I have a Protel / Elcotel / other COCOT"

1. These phones have their own controller. Green box tones won't work.
2. Options: bypass the controller and wire the coin switches/relay to the Coin Return board, or remove the coin mechanism and use it as a decorator phone.
3. If you bypass the controller: set to **Coin Return board**, use coin switches for detection.
4. Bypassing also takes away the phone's keypad circuit, hookswitch circuit, handset circuit and ringer: they lived on the controller. A Protel keypad is a plain 3 x 4 switch matrix on its DB-25 (philtel.org's pinout). The plan: a 2110V coinless phone board plus a keypad adapter board: [Keypad adapter](keypad-adapter.md).

### "I just want a cool-looking phone, no coins"

1. Connect tip and ring. Leave payphone features off.
2. It works like any other phone on Analog Redial.

---

## 6. Open questions

- [ ] Do WE 1D/1D2 phones respond to green box tones? Test on the bench with a known-good 1D and the firmware's tone output.
- [ ] Exact burst timing for reliable detection across phone models. The firmware defaults (700 ms on / 200 ms off) may need tuning.
- [ ] Should the firmware support adjustable burst timing in the web UI, or is a single set of defaults enough?
- [ ] Ringback (3 bursts) is implemented in the tone generator but not yet exposed in the UI or telephony flow. Add it when there's a use case.
