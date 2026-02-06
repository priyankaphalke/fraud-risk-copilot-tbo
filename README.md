# 🛡️ AI Fraud & Credit Risk Copilot

This project is a prototype built for **TBO VoyageHack 3.0** under the  
**Fraud, Chargebacks & Credit Risk in B2B Travel Platforms** problem statement.

It demonstrates how AI can **reason about fraud risk** using multiple behavioural signals instead of static rules.

## 🎥 Demo Video

Watch the working prototype demo here:  
👉 https://drive.google.com/file/d/1cze_WCTFT1hmNzOt76dMe6jdG1YhDD1y/view?usp=drive_link

---

## ❓ Problem

B2B travel platforms allow agencies to book using credit limits and post-paid settlements.  
This creates risks such as:
- Fraudulent bookings
- High cancellations
- Chargebacks
- Unmanaged credit exposure

Most existing systems are **static, manual, and reactive**.

---

## 🎯 Solution

This prototype acts as an **AI Fraud & Credit Risk Copilot** that:

1. Takes simulated agency behaviour as input  
2. Detects fraud-related risk signals  
3. Combines multiple signals together  
4. Generates a risk score and risk level  
5. Recommends an action (Allow / Monitor / Pause)  
6. Explains *why* the decision was made  

The focus is on **reasoning and explainability**, not black-box prediction.

---

## ⚙️ Key Features

- Multi-signal risk detection (velocity, cancellations, geo mismatch, trust)
- Normalized risk scoring
- Low / Medium / High risk classification
- Explainable AI reasoning
- Adaptive decision-making
- Synthetic data (as per problem guidelines)

---

## 🧪 Example Input
1. Agency has rapid bookings, frequent cancellations, and VPN usage


## 📤 Example Output

- Risk Score: High  
- Risk Level: High Risk  
- Recommended Action: Pause credit & manual review  
- Reasoning:
  - Unusual booking velocity detected
  - High cancellation rate observed
  - Geo-location inconsistency detected

---

## 🏗️ How It Works (Logic Flow)
Agency Behaviour Input
↓
Risk Signal Detection
↓
Risk Reasoning Engine
↓
Risk Score & Level
↓
Decision + Explainability


---

## 🛠️ Tech Stack

- Python
- Flask
- Rule-based AI reasoning
- HTML & CSS
- Synthetic data

---

## ▶️ How to Run Locally

1. Install dependencies:
- pip install -r requirements.txt

2. Run the application:
python app.py

3. Open in browser:
http://localhost:5000


---

## 🚀 Why This Approach

- Focuses on **decision-making logic**
- Avoids black-box models
- Easy to explain and trust
- Matches real-world fraud workflows
- Ready to be extended with ML models

---

## ⚠️ Disclaimer

All data used in this prototype is **synthetic** and created only for demonstration purposes.


