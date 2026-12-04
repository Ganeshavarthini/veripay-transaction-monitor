import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime, timedelta
import random

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

statuses = ["SUCCESS", "SUCCESS", "SUCCESS", "FAILED"]
methods = ["UPI", "CARD", "NEFT", "UPI", "UPI"]
payers = ["+919812345678", "+919876543210", "+919900112233", "+919988776655", "+919123456789"]

base_time = datetime.utcnow()

transactions = []
for i in range(16, 29):
    amount = random.choice([150, 320, 880, 1200, 2500, 3400, 5600, 7800, 9999, 450, 670, 1100, 4300])
    status = random.choice(statuses)
    method = random.choice(methods)
    payer = random.choice(payers)
    timestamp = base_time - timedelta(days=random.randint(0, 14), hours=random.randint(0, 23))

    transactions.append({
        "transactionId": f"TXN{i:03d}",
        "amount": amount,
        "amountPaisa": amount * 100,
        "currency": "INR",
        "status": status,
        "paymentMethod": method,
        "payerNumber": payer,
        "verificationSource": "auto_sms",
        "matchedBy": "SMS_AUTO",
        "reference": f"REF{i:03d}",
        "timestamp": timestamp,
        "createdAt": timestamp,
        "matchedAt": timestamp,
        "storeId": "vishnug270"
    })

for txn in transactions:
    db.collection("transactions").document(txn["transactionId"]).set(txn)
    print(f"Added {txn['transactionId']} - ₹{txn['amount']} - {txn['status']}")