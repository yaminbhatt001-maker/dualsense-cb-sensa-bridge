#pragma once

#include <array>
#include <cstddef>
#include <cstdint>
#include <cstring>

namespace haptic_diag {
// The USB callbacks, audio loop and BT interrupt-output queue run on core 0.
enum Counter : std::size_t {
    usb_blocks,
    usb_haptic_blocks,
    haptic_frames,
    nonzero_frames,
    haptic_overwrites,
    speaker_waits,
    active_audio_packets,
    settings_refreshes,
    bt_audio_queued,
    bt_audio_queue_drops,
    bt_audio_sent,
    bt_audio_errors,
    bt_audio_disconnected,
    bt_state_sent,
    count
};
inline constexpr uint8_t select_page = 0x31;
inline constexpr std::size_t report_size = 3 + count * sizeof(uint32_t);
static_assert(report_size <= 63);
inline std::array<uint32_t, count> counters{};
inline bool selected = false;

inline void increment(Counter counter) { ++counters[counter]; }

inline bool is_audio_packet(const uint8_t *data, uint16_t len) {
    return len >= 12 && (data[0] == 0x36 || data[0] == 0x39 ||
           (data[0] == 0x32 && data[2] == 0x91 && data[3] == 4));
}

inline void copy_report(uint8_t *buffer) {
    buffer[0] = 'H';
    buffer[1] = 'P';
    buffer[2] = 1;
    std::memcpy(buffer + 3, counters.data(), count * sizeof(uint32_t));
}
}
