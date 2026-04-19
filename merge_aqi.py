import pandas as pd
import glob
import os

data_dir = 'data'
csv_files = glob.glob(os.path.join(data_dir, '*.csv'))

dfs = []
for csv_file in csv_files:
    df = pd.read_csv(csv_file)
    dfs.append(df)

merged_df = pd.concat(dfs, ignore_index=True)
merged_df.to_csv('merged_aqi_data.csv', index=False)
print(f"Merged {len(csv_files)} files into merged_aqi_data.csv")
