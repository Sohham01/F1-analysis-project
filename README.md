# Formula 1 Analytics Hub

[![Live App](https://img.shields.io/badge/Live%20App-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://f1-analysis-proj.streamlit.app/)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Regression-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)

Interactive Formula 1 analytics dashboard and predictive modeling suite built with **Python**, **Streamlit**, **Pandas**, **Plotly**, and **Scikit-learn** on the Ergast Formula One historical database.

**Live Dashboard:** [f1-analysis-proj.streamlit.app](https://f1-analysis-proj.streamlit.app/)

## Modules

| Page | Capabilities |
| :--- | :--- |
| **Overview** | Multi-season F1 statistics, global circuit map, championship standings, and season progression |
| **Driver Analytics** | Career profiles (wins, podiums, poles, points), head-to-head comparisons, and radar charts |
| **Constructor Analytics** | Historical team points progression, teammate battles, qualifying vs. race finish comparisons |
| **Race Weekend Analysis** | Official classifications, lap pace, pit stop timing, and grid-to-finish correlation |
| **Predictive Analytics** | Linear regression finish-position model using grid position, driver experience, recent form, and constructor points, evaluated with $R^2$, MAE, and RMSE |

## Stack

- **Data & ML:** Python, Pandas, NumPy, Scikit-learn
- **Visualization & UI:** Streamlit, Plotly, Matplotlib
- **Dataset:** Ergast Formula One Historical Database (drivers, constructors, races, circuits, results, qualifying, pit stops, standings)

## Repository Layout

```text
F1-analysis-project/
├── Dashboard/
│   ├── app.py
│   ├── data_loader.py
│   ├── styles.css
│   └── Pages/
│       ├── 1_Overview.py
│       ├── 2_Drivers.py
│       ├── 3_Constructors.py
│       ├── 4_Race_Weekend.py
│       └── 5_Predictive_Analytics.py
├── Data/                     # Historical F1 CSV tables
├── Notebooks/                # Data cleaning, EDA, and predictive modeling notebooks
├── requirements.txt
├── verify.py
└── launch_board.bat
```

## Quickstart

```bash
git clone https://github.com/Sohham01/F1-analysis-project.git
cd F1-analysis-project

python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS / Linux:      source .venv/bin/activate

pip install -r requirements.txt
cd Dashboard
streamlit run app.py
```

Open `http://localhost:8501`.

## Contributors (IIM Sambalpur — Group 7)

- **Sohham Choudhary** ([@Sohham01](https://github.com/Sohham01))
- **Apurv Singh** ([@SICKKUNT](https://github.com/SICKKUNT))
- **Gaurav Singh** ([@gauravwww](https://github.com/gauravwww))
- **Livaansh Choudhary** ([@itzmelivaansh-pixel](https://github.com/itzmelivaansh-pixel))
- **Varun Sharma** ([@varunsh1812-arch](https://github.com/varunsh1812-arch))

## License

Developed for academic coursework in Data Analytics and Programming Laboratory at IIM Sambalpur.
