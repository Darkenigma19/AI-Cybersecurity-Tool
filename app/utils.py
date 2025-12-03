from scapy.all import sniff
import pandas as pd
import numpy as np
import joblib

def capture_packets(limit=100, interface=None):
    """
    Capture live network packets using Scapy (requires root/sudo privileges).

    Parameters:
    limit (int): The number of packets to capture.
    interface (str): Network interface to sniff on. If None, uses default.

    Returns:
    DataFrame: A DataFrame containing packet features.
    """
    print(f"Starting packet capture on interface: {interface or 'default'}...")
    
    # Capture packets (requires elevated privileges)
    if interface:
        packets = sniff(count=limit, iface=interface)
    else:
        packets = sniff(count=limit)
    
    data = []
    
    for pkt in packets:
        try:
            if pkt.haslayer('IP'):
                data.append({
                    'src_ip': pkt['IP'].src,
                    'dst_ip': pkt['IP'].dst,
                    'protocol': pkt['IP'].proto,
                    'length': len(pkt)
                })
            else:
                # Non-IP packets
                data.append({
                    'src_ip': None,
                    'dst_ip': None,
                    'protocol': None,
                    'length': len(pkt)
                })
        except Exception as e:
            # Skip packets that can't be parsed
            continue

    df = pd.DataFrame(data)
    print(f"Captured {len(df)} packets successfully!")
    return df

# Load pre-trained models
rf_model = joblib.load("models/random_forest_ids.pkl")
iso_model = joblib.load("models/isolation_forest_ids.pkl")

def predict_intrusions(df):
    """
    Predict intrusions using pre-trained models.

    Parameters:
    df (DataFrame): DataFrame containing packet features.

    Returns:
    dict: Predictions from both models.
    """
    df['length_norm'] = df['length'] / df['length'].max()
    df['protocol'] = df['protocol'].fillna(0)

    features = df[['length_norm', 'protocol']].fillna(0)

    y_rf = rf_model.predict(features)
    y_iso = iso_model.predict(features)
    y_iso = np.where(y_iso == -1, 1, 0)  # Convert Isolation Forest output

    # Hybrid prediction
    Hybrid_pred = np.where((y_rf == 1) | (y_iso == 1), 1, 0)
    df['is_attack'] = Hybrid_pred

    return df
