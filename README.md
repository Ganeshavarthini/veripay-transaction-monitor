# Veripay Transaction Monitor

Veripay Transaction Monitor is an Android application designed to help store managers automatically verify UPI payments, track real-time transactions, and securely manage store activity using SMS parsing and Firebase Firestore. The app monitors incoming SMS messages for UPI confirmations and instantly updates payment status inside the dashboard.

This project has been extended with a full **Data Engineering & Analytics Pipeline** built on top of the app's Firestore data — including ETL, SQL analytics, and an interactive Streamlit dashboard.

---

## 📱 Screenshots

### Login
<img src="https://raw.githubusercontent.com/Vishnug21/veripay-transaction-monitor/418577cef5ba8a7dad4f1c80264433a43298a8a7/Login%20page.jpeg" width="800"/>


### Dashboard
<img src="https://raw.githubusercontent.com/Vishnug21/veripay-transaction-monitor/418577cef5ba8a7dad4f1c80264433a43298a8a7/Dashboard.jpeg" width="800"/>

### Payment Verification
<img src="https://raw.githubusercontent.com/Vishnug21/veripay-transaction-monitor/418577cef5ba8a7dad4f1c80264433a43298a8a7/Payment%20Verified.jpeg" width="800"/>


---

## 📊 Data Analytics Pipeline

The `veripay_analytics/` folder contains a complete data engineering project built on top of Veripay's Firestore data.

### Pipeline Architecture
```
Firestore → Python ETL → SQLite → SQL Analytics → Streamlit Dashboard
```

### Scripts
| File | Purpose |
|------|---------|
| `fetch_transactions.py` | Extracts data from Firestore, cleans and transforms it using Pandas, saves to CSV |
| `load_to_sqlite.py` | Loads cleaned CSV into a local SQLite database |
| `analyze.py` | Runs SQL queries — daily averages, peak hours, success rates, top transactions |
| `dashboard.py` | Interactive Streamlit dashboard with charts and KPI metrics |
| `seed_transactions.py` | Seeds realistic test transactions into Firestore |

### Dashboard Features
- Total transactions, revenue, and success rate KPIs
- Daily revenue trend (line chart)
- Transaction status breakdown (pie chart)
- Peak transaction hours (bar chart)
- Full transaction table

### How to Run
```bash
# Install dependencies
python -m pip install firebase-admin pandas streamlit plotly

# Run the pipeline
python fetch_transactions.py
python load_to_sqlite.py

# Launch dashboard
python -m streamlit run dashboard.py
```

> Note: Requires a valid `serviceAccountKey.json` from Firebase Console (not included in repo for security).

---

## 🚀 Features
✔ Automatic SMS-Based Payment Verification  
✔ Dashboard with Real-Time Updates  
✔ Sorting & Filtering Options  
✔ Daily & All-Time Ledger  
✔ Manual Payment Verification  
✔ Firestore Integration  
✔ Data Engineering Pipeline  
✔ Interactive Analytics Dashboard  
✔ Login & Registration  

---

## 🛠️ Tech Stack

### Android App
* Android Studio (Kotlin)
* Firebase Authentication
* Firebase Firestore
* SMS Manager / Notification Listener
* RecyclerView + Adapters
* MVVM-like architecture

### Data Engineering
* Python, Pandas, SQLite
* Streamlit, Plotly
* Firebase Admin SDK

---

## 🔧 Firebase Structure

**users → {uid}**
| Field | Type | Description |
|-------|------|-------------|
| storeId | String | The store associated with the user |
| email | String | Login email |

**transactions → {transactionId}**
| Field | Type | Description |
|-------|------|-------------|
| amount | Number | Transaction amount |
| reference | String | UPI reference ID |
| status | String | SUCCESS / FAILED |
| timestamp | Timestamp | Transaction date |
| matchedBy | String | SMS / Manual |
| storeId | String | Store associated with the user |

---

## 🔐 Firestore Rules Summary
* Users can only read/write their own store's transactions.
* No user can access another store's data.
* Test data seeding allowed only for authenticated users.

---

## 📲 Installation Instructions

**Option 1 — Install APK (Debug)**
1. Download `app-debug.apk` from the GitHub Releases section
2. Install the APK
3. Allow Install unknown apps if prompted

**Option 2 — Build inside Android Studio**
1. Clone the repo
2. Open in Android Studio
3. Connect phone or run emulator
4. Click Run ▶

---

## 🧪 Testing the App

**Automatic Verification via SMS**

Send this SMS to your phone to test:
```
Dear UPI user, Rs.500.00 credited to your a/c XX1234 by UPI Ref No 318547291055. If not done by you call 1800111.
```
