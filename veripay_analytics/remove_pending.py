import firebase_admin
from firebase_admin import credentials, firestore

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

pending = db.collection("transactions").where("status", "==", "PENDING").stream()

count = 0
for doc in pending:
    doc.reference.delete()
    count += 1

print(f"Deleted {count} PENDING transactions.")