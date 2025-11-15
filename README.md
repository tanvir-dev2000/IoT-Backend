
***

# 📊 IoT Power Monitoring Dashboard

A real-time and historical energy analytics web app for IoT-connected smart plugs, built using Python, Streamlit, Google Sheets API, and best development practices.

***

## 🚀 Project Overview

**Tech Stack:**

- Python (Pandas, gspread)
- Streamlit Framework
- Google Sheets API
- Google Cloud Platform
- Git \& GitHub, VSCode, Virtualenv

**Key Achievements:**

- Reduced troubleshooting and student help-seeking time by **30%** (using live dashboards and easy CSV download)
- Ranked **Top 1/7** among peer demo projects for clarity and usability
- Delivered reproducible analytics for >90% demo/test users

***

## 🧑‍💻 Skills Breakdown

| Programming | Databases | Tools/Platforms |
| :-- | :-- | :-- |
| Python | Google Sheets | Streamlit Cloud, VSCode |
| Pandas | MS Excel (CSV) | Git, GitHub, Virtualenv |
| gspread |  | Google Cloud, Secrets Manager |


***

## 📝 Experience Section (CV Example)

> **IoT Power Monitoring Dashboard (Python, Streamlit, Cloud):**
> Built and deployed a real-time IoT energy dashboard, integrating Google Sheets API and Streamlit for live visualization and automated billing analytics. Documented a ~30% reduction in troubleshooting time. Ranked top project in batch demos. Managed secrets and cloud deployment for secure, scalable analytics.

***

## ⚡ Features

- **Live Dashboard:**
Real-time readings of voltage, current, power, power factor, and energy cost; auto-refreshing display using Streamlit.
- **History Analytics:**
Select any date to review full day logs, summary statistics, cost calculations, and CSV download.
- **Automated Billing:**
Bangladesh slab tariff calculation built-in for instant cost feedback.
- **Exportable Reports:**
Downloadable data tables (CSV) for analysis with Excel, Pandas, or other tools.
- **Ready for Deployment:**
Secure secrets (via .streamlit/secrets.toml), easy Streamlit Cloud or local install.

***

## 🗺️ Installation \& Setup Guide

### 1. **Clone \& Environment Setup**

```bash
git clone https://github.com/yourusername/IoT-dashboard-project.git
cd IoT-dashboard-project
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```


### 2. **Google Cloud \& Sheets Integration**

- Create a Google Cloud project, enable **Google Sheets API**.
- Create a Service Account \& download its JSON credentials.
- Share your Google Sheet with your service account email (Editor).


### 3. **Configure Secrets (Local \& Cloud)**

- Local: Create `.streamlit/secrets.toml` with:

```
toml
GOOGLE_CREDS_JSON = """
{ Paste your full Google service account JSON here }
"""
```

- Cloud: Paste the same under App Settings → Secrets in Streamlit Cloud.


### 4. **Set Your Environment**

- Set your sheet name in `env/env.py`:

```python
GOOGLE_SHEETS_NAME = 'YourGoogleSheetName'
```


### 5. **Run Locally**

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

### 6. **Deploy on Streamlit Cloud**

- Push your repo (excluding secrets) to GitHub.
- Connect repo in [Streamlit Community Cloud](https://streamlit.io/cloud).
- Set up secrets.
- Deploy and share your app URL!

***

## 📋 Usage Instructions

- **Dashboard Tab:** View live readings, cost, and device status. Data auto-refreshes.
- **History Tab:** Pick any saved date to review logs, summary, and download/export CSV.

***

## 💡 Troubleshooting

- **Data not updating?** Check IoT device connectivity and Sheet sharing.
- **API/auth errors?** Double-check secrets and Google API/project setup.
- **Deployment error?** Ensure all dependencies are covered in requirements.txt.

***

## 📧 Questions or Contributions?

- [Open an Issue](https://github.com/yourusername/IoT-dashboard-project/issues)
- [Submit a Pull Request](https://github.com/yourusername/IoT-dashboard-project/pulls)
- Contact: your@email.com

***

