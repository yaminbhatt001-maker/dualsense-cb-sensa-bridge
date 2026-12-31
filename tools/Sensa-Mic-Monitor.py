"""Read-only Sensa/Pico microphone diagnostic monitor.

Reads feature reports 0xF7 (config), 0xF8 (version) and 0xF9
(RSSI/audio flags/mic counters/BT report counters) from the Pico's
DualSense-style HID interface. It never sends a feature report and
never changes firmware or settings.

Baseline 0xF9 layout from the supplied source snapshot (after the
optional HID report-ID byte):
  [0]     RSSI (signed)
  [1]     flags: bit7 valid, bit0 host mic interface active and
          mic_select != disable, bit1 speaker active
  [2]     marker 0x4D ('M')
  [3:15]  mic_reports, mic_decodes, mic_usb_bytes (uint32 LE)
  [15:63] five (report_key, count) pairs, then 0xFFFFFFFF and the
          overflow/other-report count
PBZ1/PBZ2 diagnostic firmware repurposes 0xF9; this script detects
that signature and stops instead of misinterpreting the counters.
"""

import struct
import time

VID = 0x054C
PID = 0x0CE6
MIC_SELECT = {0: "auto", 1: "built-in", 2: "headphone", 3: "disabled"}


def strip_report_id(raw, report_id):
    raw = bytes(raw)
    if raw[:1] == bytes([report_id]):
        return raw[1:]
    return raw


def parse_f9(raw):
    payload = strip_report_id(raw, 0xF9)
    if payload[:4] in (b"PBZ1", b"PBZ2"):
        return {"diagnostic": payload[:4].decode("ascii")}
    if len(payload) < 15 or payload[2] != 0x4D:
        raise ValueError(
            "Unexpected 0xF9 layout (len=%d, first bytes=%s)"
            % (len(payload), payload[:8].hex(" "))
        )
    counters = struct.unpack_from("<3I", payload, 3)
    reports = []
    overflow = None
    if len(payload) >= 63:
        words = struct.unpack_from("<12I", payload, 15)
        for i in range(5):
            key, count = words[2 * i], words[2 * i + 1]
            if key:
                reports.append(
                    {
                        "report": key & 0xFF,
                        "mic_flag": (key >> 8) & 1,
                        "length": key >> 16,
                        "count": count,
                    }
                )
        overflow = words[11]
    rssi = struct.unpack_from("<b", payload, 0)[0]
    return {
        "rssi": rssi,
        "flags": payload[1],
        "counters": counters,
        "reports": reports,
        "overflow": overflow,
    }


def parse_config(raw):
    payload = strip_report_id(raw, 0xF7)
    if len(payload) < 24:
        return None
    # Config_body is packed; offsets match the supplied config.h and
    # the Routes.py checks (speaker_select=16, packet_mode=22).
    return {
        "version": payload[0],
        "mic_select": payload[15],
        "speaker_select": payload[16],
        "packet_mode": payload[22],
    }


def parse_version(raw):
    payload = strip_report_id(raw, 0xF8)
    text = payload.split(b"\x00", 1)[0]
    return "".join(chr(b) for b in text if 32 <= b < 127).strip()


def find_pico(hid):
    candidates = []
    for info in hid.enumerate(VID, PID):
        if info.get("usage_page") != 1 or info.get("usage") != 5:
            continue
        device = hid.device()
        try:
            device.open_path(info["path"])
            state = parse_f9(device.get_feature_report(0xF9, 64))
            candidates.append((device, state))
        except Exception:
            device.close()
    if len(candidates) != 1:
        for device, _ in candidates:
            device.close()
        raise SystemExit(
            "Need exactly one Pico bridge with a readable 0xF9 report; "
            "found %d. Unplug the Sensa's direct USB cable, keep only "
            "the Pico connected, and check HidHide visibility."
            % len(candidates)
        )
    return candidates[0]


def main():
    try:
        import hid
    except ImportError:
        raise SystemExit("hidapi is missing. Install it with: py -m pip install hidapi")

    device, first = find_pico(hid)
    try:
        if "diagnostic" in first:
            print(
                "%s diagnostic firmware detected. Its 0xF9 report is "
                "repurposed, so mic counters cannot be read on this build."
                % first["diagnostic"]
            )
            return

        try:
            version = parse_version(device.get_feature_report(0xF8, 64))
        except Exception:
            version = ""
        try:
            config = parse_config(device.get_feature_report(0xF7, 64))
        except Exception:
            config = None

        print("Pico firmware version:", version or "(not reported)")
        if config:
            print(
                "Config: mic_select=%d (%s), speaker_select=%d, packet_mode=%d"
                % (
                    config["mic_select"],
                    MIC_SELECT.get(config["mic_select"], "unknown"),
                    config["speaker_select"],
                    config["packet_mode"],
                )
            )
        print("RSSI:", first["rssi"], "flags: 0x%02X" % first["flags"])
        print(
            "Open Windows microphone test/recording, select the Pico/"
            "DualSense mic endpoint, make sure the Sensa mute light is "
            "off, then press Enter here."
        )
        input()
        print("Recording counters for 15 seconds. Speak close to the Sensa and tap near its mic.")

        start = parse_f9(device.get_feature_report(0xF9, 64))
        if "diagnostic" in start:
            raise SystemExit("Firmware changed during the test; stopping.")
        previous = start["counters"]
        began = time.monotonic()
        latest = start
        while time.monotonic() - began < 15:
            time.sleep(0.5)
            latest = parse_f9(device.get_feature_report(0xF9, 64))
            delta = tuple(
                (now - before) & 0xFFFFFFFF
                for now, before in zip(latest["counters"], previous)
            )
            previous = latest["counters"]
            print(
                "%4.1fs flags=0x%02X mic_reports +%d  decodes +%d  usb_bytes +%d"
                % (
                    time.monotonic() - began,
                    latest["flags"],
                    delta[0],
                    delta[1],
                    delta[2],
                )
            )

        total = tuple(
            (now - before) & 0xFFFFFFFF
            for now, before in zip(latest["counters"], start["counters"])
        )
        print("\nTOTAL mic_reports=%d decodes=%d usb_bytes=%d" % total)
        print("Bluetooth interrupt reports seen by Pico:")
        for item in latest["reports"]:
            print(
                "  report=0x%02X length=%d mic_flag=%d count=%d"
                % (item["report"], item["length"], item["mic_flag"], item["count"])
            )
        if latest["overflow"] is not None:
            print("  other/overflow count=%d" % latest["overflow"])
        print("\nSend Yamin's assistant this whole output.")
    finally:
        device.close()


if __name__ == "__main__":
    main()
