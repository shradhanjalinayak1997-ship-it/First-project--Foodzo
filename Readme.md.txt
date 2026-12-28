markdown
# 🍔 Foodzo - Data Cleaning & Exploration Dashboard

An interactive web application built with **Python**, **Streamlit**, and **Pandas** to explore, inspect, and clean food dataset records. 

## ✨ Features

* **Custom UI Styling:** Features a warm cream main container (`#FFF8F0`), a soft peach sidebar (`#FFE8D6`), and custom typography for the **Foodzo** header.
* **Sidebar Navigation:** Quick-access buttons with icons to toggle between different data views:
  * 🛠️ **Dataset:** Displays the complete raw dataset loaded from `dataset.csv`.
  * 📊 **Missing Values:** Shows a column-by-column breakdown of null/missing entries.
  * 🔍 **Total Missing Values:** Calculates the total count of missing data points across the entire dataset.
  * 🔢 **Missing Records:** Filters and displays specific rows where the `Rating` column is missing (`NaN`).
  * ⚠️ **Filling the Values:** Imputes missing values in the `Rating` column with `0` and displays the updated dataframe.

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **Framework:** [Streamlit](https://streamlit.io)
* **Data Manipulation:** [Pandas](https://pydata.org)

## 📂 Project Structure

```text
foodzo-dashboard/
├── app.py              # Main Streamlit application script
├── dataset.csv         # Input dataset containing food & rating records
└── README.md           # Project documentation
```

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com
cd your-repo-name
```

### 2. Install dependencies
Make sure you have Python installed, then install the required libraries:
```bash
pip install streamlit pandas
```

### 3. Run the application
Ensure `dataset.csv` is in the same directory as your script (e.g., `app.py`), then launch the app:
```bash
streamlit run app.py
```

## 📊 Dataset Requirements

To run without errors, `dataset.csv` should be placed in the root folder and include a **`Rating`** column used for filtering and null-value imputation.

---

### 👩‍💻 Author
**Shradhanjali Nayak**  
Data Scientist & Data Analyst | Bhubaneswar, Odisha  