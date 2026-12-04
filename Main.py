import pandas as pd
import requests
import time

df = pd.read_excel("sample_data.xlsx")
df = df.dropna()
print(f"Total records: {len(df)}")

API_URL = "https://jsonplaceholder.typicode.com/posts"
success = 0
for index, row in df.iterrows():
    r = requests.post(API_URL, json=row.to_dict(), timeout=10)
    if r.status_code in [200, 201]:
        success += 1
        print(f"Row {index+1} Sent")
    time.sleep(0.5)

print(f"Done: {success}/{len(df)} sent")
