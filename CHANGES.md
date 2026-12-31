# Changes vs upstream DS5Dongle v0.8.0
- src/audio.cpp / audio.h: haptic resume refresh after ~250ms silence; mic keep-alive; explicit mic unmute
- src/config.cpp / config.h: Sensa defaults
- src/cmd.cpp, src/main.cpp: diagnostics (0xF9 counters), Sensa handling
- tools/Sensa-Mic-Monitor.py: read-only mic diagnostic
