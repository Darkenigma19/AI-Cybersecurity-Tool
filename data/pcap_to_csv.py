import pyshark
import pandas as pd

#Load the pcap file
cap = pyshark.FileCapture('sample_capture.pcapng')

data = []

for pkt in cap:
    try:
        packet_info = {
            'No.': pkt.number,
            'Time': pkt.sniff_time,
            'Source': pkt.ip.src,
            'Destination': pkt.ip.dst,
            'Protocol': pkt.highest_layer,
            'Length': pkt.length,
            'Info': str(pkt.highest_layer)
        }
        data.append(packet_info)
    except AttributeError:
        # Skip packets that do not have IP layer
        continue

# Create a DataFrame
df = pd.DataFrame(data)
# Save to CSV
df.to_csv('sample_capture.csv', index=False)
print("PCAP file has been converted to CSV successfully.")