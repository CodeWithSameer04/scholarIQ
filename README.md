# 📚 ScholarIQ

**ScholarIQ** is an intelligent student performance analytics system built to make attendance, marks, and behavior insights actually *understandable* — not a chaotic mess of spreadsheets.

A modern data dashboard for teachers, students, and institutions.

---

## 🚀 Features

### ✔ Attendance Tracking  
Pulls in student attendance data (AKTU-style compatible) and visualizes it cleanly.

### ✔ Marks & Performance Insights  
Graphs, patterns, predictions — way better than plain tables.

### ✔ Data Visualization  
Beautiful, interactive charts using **Plotly**, **Matplotlib**, and **Pandas**.

### ✔ Import Your Own Dataset  
Upload CSV/Excel files and get instant analytics.

### ✔ User-Friendly Dashboard  
Fast, responsive UI built using **Streamlit**, optimized for desktop + mobile.

---

## 🛠 Tech Stack

- **Python**
- **Streamlit** – Dashboard UI  
- **Pandas** – Data cleaning  
- **SQLite** – Optional local storage  
- **Plotly / Matplotlib** – Data visualization  
- **GitHub Actions** (optional CI/CD)

---

## 📥 Installation & Setup

Run all steps in **one go**:

``bash
# 1. Clone the repository
git clone https://github.com/CodeWithSameer04/scholarIQ.git
cd scholarIQ

# 2. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
streamlit run app.py


## 📊 How ScholarIQ Works

1. Upload your dataset (attendance, marks, etc.)  
2. ScholarIQ automatically cleans and analyzes the data  
3. Dashboard shows:  
   - 🔻 Low attendance students  
   - ⭐ Top performers  
   - 📝 Subject-wise analytics  
   - 📈 Trend charts  
   - 📊 Summary stats  

---

## 🧩 Project Structure
| File           | Description                                |
|----------------|--------------------------------------------|
| app.py         | Main Streamlit application entry point    |
| dashboard.py   | Dashboard UI and visualization logic      |
| data_tools.py  | Data processing and transformation utils  |
| explorer.py    | Data exploration module                    |
| prediction.py  | Prediction and analytics logic            |
| report_gen.py  | Report generation module                   |
| auth.py        | Authentication logic (if implemented)     |
| utils.py       | Common helper functions                    |
| README.md      | Project documentation                      |
