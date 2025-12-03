# scripts/test_pyshark.py
import pyshark
cap = pyshark.FileCapture('data/sample.pcap', only_summaries=True)
for i, pkt in enumerate(cap):
    print(i, pkt)
    if i >= 4:
        break
cap.close()
