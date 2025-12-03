import pandas as pd

df = pd.read_csv("network_dataset.csv")

# Drop duplicate rows and missing values
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

#Convert categorical 'protocol' column to numerical 
df['Protocol'] = df['Protocol'].astype('category').cat.codes

#Normalize 'Length' column
df['Length'] = (df['Length'] - df['Length'].min()) / (df['Length'].max() - df['Length'].min())

df.to_csv("cleaned_network_dataset.csv", index=False)
print("✅ Cleaned dataset saved as cleaned_network_dataset.csv")