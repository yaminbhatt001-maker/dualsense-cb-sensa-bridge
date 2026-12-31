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
