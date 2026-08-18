
## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Git

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/YOUR-USERNAME/fda-drug-analytics-dashboard.git
cd fda-drug-analytics-dashboard
```

2. **Create Python virtual environment**
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Download the FDA data**
```bash
python download_data.py
```

5. **Explore the data**
```bash
jupyter notebook notebooks/01_exploration.ipynb
```

6. **Run the dashboard**
```bash
streamlit run dashboard/app.py
```

## 📊 Data Source

Data is obtained from the [FDA Drugs@FDA database](https://www.fda.gov/drugs/drug-approvals-and-databases/drugsfda-data-files), updated daily by the FDA.

**Key Files in the Dataset:**
- `APPLICATIONS.txt` - Drug application information
- `PRODUCTS.txt` - Product details (dosage, form, route)
- `SUBMISSIONS.txt` - Review submission details
- `REVIEWS.txt` - FDA review information
- `MARKETING_CATEGORY.txt` - Classification reference

## 🔍 Key Analysis Questions

1. What are the trends in FDA drug approvals over time?
2. Which therapeutic categories receive the most approvals?
3. How long does the FDA take to review drugs on average?
4. Which manufacturers dominate the market?
5. What's the distribution of approval pathways (Standard vs Accelerated)?

## 🛠️ Tech Stack

- **Python 3.11** - Core language
- **Pandas** - Data manipulation
- **Plotly** - Interactive visualizations
- **Streamlit** - Dashboard framework
- **Jupyter** - Exploratory analysis

## 📝 Workflow

1. **Data Exploration** → Jupyter notebook to understand the data
2. **Data Processing** → Python scripts to clean and prepare data
3. **Analysis** → Answer key questions about drug approvals
4. **Dashboard** → Build interactive Streamlit app for visualization
5. **Documentation** → Polish README and add insights

## 📦 Next Steps

- [ ] Download FDA data
- [ ] Explore data structure in Jupyter
- [ ] Clean and process data
- [ ] Create visualizations
- [ ] Build Streamlit dashboard
- [ ] Deploy dashboard
- [ ] Write analysis insights

---

**Status**: 🚀 In Development