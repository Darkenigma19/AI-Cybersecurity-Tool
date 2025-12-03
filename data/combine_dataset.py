import pandas as pd

normal = pd.read_csv("sample_capture.csv")
attack = pd.read_csv("attack_traffic.csv")

normal["label"] = 0   # 0 = Normal
attack["label"] = 1   # 1 = Attack

df = pd.concat([normal, attack], ignore_index=True)
df.to_csv("network_dataset.csv", index=False)

print("✅ Combined and labeled dataset saved as network_dataset.csv")
