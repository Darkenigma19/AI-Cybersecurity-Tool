#!/usr/bin/env python3
"""Generate a small sample pcap file for testing purposes."""

from scapy.all import IP, TCP, UDP, ICMP, Ether, wrpcap
from scapy.layers.dns import DNS, DNSQR

def generate_sample_pcap():
    """Create sample packets and write them to a pcap file."""
    packets = []
    
    # Packet 1: TCP SYN
    pkt1 = Ether()/IP(src="192.168.1.100", dst="192.168.1.1")/TCP(sport=12345, dport=80, flags="S")
    packets.append(pkt1)
    
    # Packet 2: TCP SYN-ACK
    pkt2 = Ether()/IP(src="192.168.1.1", dst="192.168.1.100")/TCP(sport=80, dport=12345, flags="SA")
    packets.append(pkt2)
    
    # Packet 3: TCP ACK
    pkt3 = Ether()/IP(src="192.168.1.100", dst="192.168.1.1")/TCP(sport=12345, dport=80, flags="A")
    packets.append(pkt3)
    
    # Packet 4: DNS query
    pkt4 = Ether()/IP(src="192.168.1.100", dst="8.8.8.8")/UDP(sport=53210, dport=53)/DNS(rd=1, qd=DNSQR(qname="example.com"))
    packets.append(pkt4)
    
    # Packet 5: ICMP ping
    pkt5 = Ether()/IP(src="192.168.1.100", dst="8.8.8.8")/ICMP()
    packets.append(pkt5)
    
    # Packet 6: HTTP GET (simplified)
    pkt6 = Ether()/IP(src="192.168.1.100", dst="192.168.1.1")/TCP(sport=12345, dport=80, flags="PA")/"GET / HTTP/1.1\r\nHost: example.com\r\n\r\n"
    packets.append(pkt6)
    
    # Write to pcap file
    output_file = "data/sample.pcap"
    wrpcap(output_file, packets)
    print(f"Generated {len(packets)} packets in {output_file}")
    print("Packet summary:")
    for i, pkt in enumerate(packets, 1):
        print(f"  {i}. {pkt.summary()}")

if __name__ == "__main__":
    generate_sample_pcap()
