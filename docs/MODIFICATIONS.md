# Modification history
Upstream: DS5Dongle v0.8.0 (awalol, MIT).
Sensa changes: haptic audio-settings refresh after ~250ms silence (audio.cpp),
Sensa config defaults (config.cpp/h), diagnostic HID counters 0xF9 (cmd.cpp),
mic explicit unmute + keep-alive (audio.cpp), main/bt integration.
Note: no separate haptic_diag.h exists in the working source; diagnostics
live in cmd.cpp/audio.cpp. Nothing was invented to fill that name.

## Restored haptic diagnostics (verified against original tree)
src/haptic_diag.h restored exactly: counters usb_blocks, usb_haptic_blocks,
haptic_frames, nonzero_frames, haptic_overwrites, speaker_waits,
active_audio_packets, settings_refreshes, bt_audio_queued,
bt_audio_queue_drops, bt_audio_sent, bt_audio_errors, bt_audio_disconnected,
bt_state_sent. Report: select page 0x31 via report 0xF6, layout 'H','P',1 +
uint32 counters. Integrations restored in audio.cpp, bt.cpp, cmd.cpp.
Microphone diagnostics + keep-alive/unmute preserved. Motor-power workaround
restored in main.cpp.
