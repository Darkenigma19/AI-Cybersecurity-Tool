# scripts/test_capture.py
import os
import sys
from scapy.all import sniff, IP, TCP

def pkt_handler(pkt):
    if IP in pkt:
        ip = pkt[IP]
        print(f"{ip.src} -> {ip.dst} proto={ip.proto} len={len(pkt)}")
    else:
        print(pkt.summary())

if __name__ == "__main__":
    print("Sniffing 5 packets on interface 'lo' (adjust if needed)...")

    # Quick privilege check: opening AF_PACKET raw sockets requires root or the
    # CAP_NET_RAW capability on Linux. Provide a clear message rather than
    # letting a raw PermissionError traceback confuse users.
    if os.geteuid() != 0:
        sys.stderr.write(
            "Permission denied: packet capture requires root privileges or capabilities.\n"
        )
        sys.stderr.write(
            "Run the script with sudo, e.g.:\n  sudo python3 /path/to/test_capture.py\n"
        )
        sys.stderr.write(
            "Or grant the Python interpreter the necessary capabilities (use with care):\n"
        )
        sys.stderr.write(
            "  sudo setcap cap_net_raw,cap_net_admin+eip $(readlink -f $(which python3))\n"
        )
        sys.exit(1)

    try:
        sniff(count=5, iface="lo", prn=pkt_handler)
    except PermissionError:
        sys.stderr.write(
            "PermissionError: unable to open raw socket. Ensure you run as root or have CAP_NET_RAW.\n"
        )
        sys.exit(1)
