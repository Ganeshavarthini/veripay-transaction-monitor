import firebase_admin
from firebase_admin import credentials, firestore

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

failed = db.collection("transactions").where("status", "==", "FAILED").stream()

count = 0
for doc in failed:
    doc.reference.delete()
    count += 1

print(f"Deleted {count} FAILED transactions.")