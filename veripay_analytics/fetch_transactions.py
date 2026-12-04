import firebase_admin
from firebase_admin import credentials, firestore
import pandas as pd

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

docs = db.collection("transactions").stream()

data = []
for doc in docs:
    d = doc.to_dict()
    d["doc_id"] = doc.id
    data.append(d)

df = pd.DataFrame(data)

df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True)
df["status"] = df["status"].str.upper().str.strip()

print(df.shape)
print(df.head())
df.to_csv("transactions.csv", index=False)
print("Saved to transactions.csv")