<<<<<<< HEAD
# dualsense5-CB-sensa-bridge

Modified DS5Dongle firmware adapted and experimentally enhanced for the
**Cosmic Byte Sensa** controller, running on **Raspberry Pi Pico 2 W (RP2350)**.
Also works with the PS5 DualSense. PC → USB → Pico 2 W → Bluetooth → controller;
the PC sees a wired DualSense-style controller (VID 054C, PID 0CE6).

## Hardware requirements
- Raspberry Pi Pico 2 W
- Cosmic Byte Sensa or PS5 DualSense controller
- Windows PC, USB cable

## Features
- Bluetooth controller connectivity (input, touchpad, gyro)
- HD haptics with **haptic recovery**: audio settings refresh when haptic
  samples return after ~250 ms silence — fixes weak/lost haptics on Sensa
- Adaptive triggers, controller speaker forwarding
- Haptic/audio packet diagnostics + diagnostic HID interface (feature report 0xF9)
- Microphone diagnostic counters (reports/decodes/USB bytes) + monitor tool
- Experimental Sensa motor-power update workaround

## Current limitations (honest status)
- Built-in microphone over Bluetooth: endpoint detected, audio streaming
  **not yet verified working** — under investigation with diagnostic counters
- Wireless HD haptics verified on Sensa with the included release UF2;
  not claimed universal for every game/controller revision
- Sensa battery ~3–6 hours (manufacturer confirmed)

## Install (ready firmware)
1. Hold BOOTSEL on Pico 2 W, plug into PC, release — drive `RP2350` appears
2. Copy `release/dualsense5-CB-sensa-bridge.uf2` onto the drive
3. Pico reboots as the bridge; pair controller over Bluetooth

## Build from source (Windows PowerShell)
Requirements: Pico SDK 2.3.0, Arm GNU toolchain, CMake, Ninja.
```powershell
git clone --recurse-submodules https://github.com/yaminbhatt001-maker/dualsense-cb-sensa-bridge.git
cd dualsense-cb-sensa-bridge
cmake -S . -B build -G Ninja -DPICO_BOARD=pico2_w
cmake --build build
```
Output: `build/ds5-bridge.uf2`. Submodules `lib/opus`, `lib/WDL` come from upstream.

## Troubleshooting
- Haptics weak after pause → use release UF2 (contains resume fix)
- Mic shows 0 in Windows → run `tools/Sensa-Mic-Monitor.py` during mic test
- Controller not pairing → forget device in Windows, re-pair via Pico

## Attribution & modification history
Based on **DS5Dongle v0.8.0 by awalol** (MIT — see LICENSE). Upstream code
preserved; Sensa modifications by Yamin Bhatt in `src/audio.cpp`, `audio.h`,
`bt.cpp`, `cmd.cpp`, `config.cpp`, `config.h`, `main.cpp`: haptic resume
refresh, Sensa defaults, mic diagnostics/unmute/keep-alive, 0xF9 counters.
Not affiliated with Sony or Cosmic Byte.
=======
# Sensa Bridge — Cosmic Byte Sensa & PS5 DualSense on PC

Custom Raspberry Pi Pico 2 W bridge firmware that makes the **Cosmic Byte Sensa**
and the **PS5 DualSense** work wirelessly on PC with **strong, smooth HD haptics**,
based on the open-source [DS5Dongle](https://github.com/awalol/DS5Dongle) project
(MIT, by awalol).

PC → USB → Pico 2 W → Bluetooth → controller. The PC sees a wired
DualSense-style controller (VID 054C, PID 0CE6), so games get native
DualSense features: HD haptics, adaptive triggers, speaker, touchpad, gyro.

## Supported controllers
- **Cosmic Byte Sensa** — HD haptics fixed by this fork (see below)
- **PS5 DualSense** — full HD haptics, adaptive triggers, speaker over Bluetooth

## The problem this fork fixes
The Sensa imitates a DualSense, but with the stock bridge its HD haptics were
weak/inconsistent over Bluetooth: after a short silence in the haptic stream,
effects did not come back properly.

## The fix
- **Haptic resume fix:** when non-zero haptic samples return after ~250 ms of
  silence, the firmware reapplies the controller audio settings
  (`refresh_controller_audio_settings()`), restoring full-strength HD haptics.
- Sensa-tested configuration defaults (packet mode, gains, polling).
- Built-in microphone investigation: explicit unmute on capture, mic keep-alive
  re-send, and a read-only diagnostic monitor (`tools/Sensa-Mic-Monitor.py`).
- Diagnostic counters over feature report 0xF9 for hardware debugging.

## Hardware
- Raspberry Pi Pico 2 W (RP2350)
- Cosmic Byte Sensa or PS5 DualSense (Bluetooth)
- Windows PC

## Status
- HD haptics: working, strong and smooth on Sensa (hardware-tested)
- Adaptive triggers / speaker: working
- Built-in mic over Bluetooth: endpoint detected, audio streaming under investigation
- Sensa battery: ~3–6 hours expected (manufacturer confirmed)

## Credits & licence
Based on DS5Dongle by awalol — see `LICENSE-upstream` (MIT).
Sensa-specific changes by Yamin Bhatt. Not affiliated with Sony or Cosmic Byte.
>>>>>>> origin/main
