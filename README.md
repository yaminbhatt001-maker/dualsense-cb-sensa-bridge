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
