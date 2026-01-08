# AI Hospital Resource Optimization System


---

## 📌 Overview
Hospitals face continuous challenges in managing limited resources such as beds and staff, especially during demand surges and emergencies.  
This project presents an **AI-powered Hospital Resource Optimization System** that supports operational decision-making by analyzing demand, capacity, and constraints to recommend optimal resource allocation.

Unlike traditional analytics dashboards, this system focuses on **optimization intelligence and scenario-based planning**.

---

## 🎯 Key Objectives
- Optimize allocation of hospital beds and staff
- Identify critical and high-priority wards
- Support proactive planning through what-if simulations
- Reduce operational bottlenecks and patient risk

---

## 🧠 How the System Works

1. Hospital resource data is uploaded (beds, staff, admissions)
2. The system estimates projected demand
3. Capacity constraints are evaluated
4. Priority levels are assigned (Critical / High / Medium / Stable)
5. Actionable recommendations are generated
6. What-if scenarios simulate demand surges

---

## ⚙️ Key Features
- Priority-based resource optimization
- What-if demand surge simulation
- Executive operational KPIs
- Ward-level actionable recommendations
- Downloadable optimization report
- Cloud-deployed interactive dashboard

---

## 📊 Sample Use Case
- Hospital administrators simulate a 20–30% patient surge
- System highlights critical wards
- Recommends bed reallocation or staff reassignment
- Supports faster, data-driven operational decisions

---

## 🏥 Intended Users
- Hospital administrators
- Operations managers
- Emergency coordinators
- Healthcare planning teams

---

## 🧪 Technology Stack
- Python
- Pandas
- Streamlit
- Rule-based optimization logic
- Scenario simulation

---

## 📂 Project Structure
app.py → Streamlit dashboard
optimization_engine.py → Optimization & decision logic
hospital_data.csv → Sample hospital dataset
requirements.txt → Dependencies


---

## 🚀 How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py


Upload hospital_data.csv to test the system.
