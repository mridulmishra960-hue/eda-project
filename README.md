# 🔍 Exploratory Data Analysis (EDA) Project

Student performance dataset ko analyze karke patterns aur trends discover karne wala project.

## 📌 Project Overview
Is project mein ek student dataset ka deep EDA kiya gaya hai:
- Statistical summaries (mean, median, std dev, skewness)
- Correlation analysis (kaunse factors exam score ko sabse zyada affect karte hain)
- Group-wise comparisons (gender, parental education, socioeconomic status ke hisab se)
- 9-panel visual dashboard se pura data story present kiya gaya hai

## 📂 Folder Structure
```
eda-project/
│
├── data/
│   └── student_performance.csv     # dataset (500 students)
│
├── outputs/
│   ├── statistical_summary.csv     # descriptive stats
│   ├── correlation_matrix.csv      # correlation table
│   ├── dashboard.png               # 9-panel visual dashboard
│   └── insights_report.txt         # structured findings report
│
├── eda_analysis.py                 # main script
└── README.md
```

## 🔑 Key Features
- Statistical summaries aur distribution plots
- Correlation heatmap se key influencing factors identify kiye gaye
- Categorical group comparisons (boxplots, violin plots) se insights nikale gaye
- Structured text report jisme findings clearly likhi gayi hain

## 📊 Expected Outcome
Analytical thinking aur data exploration skills develop karna.

## ▶️ How to Run
```bash
pip install pandas numpy matplotlib seaborn
python eda_analysis.py
```
Results `outputs/` folder mein save honge.

## 🛠️ Tech Stack
- Python
- Pandas, NumPy
- Matplotlib, Seaborn

## 📈 Key Insights
- **Study hours** ka exam score ke saath sabse strong correlation hai (0.72)
- **Attendance %** ka bhi moderate positive correlation hai (0.35)
- Higher **parental education** aur **socioeconomic status** wale students average mein better score karte hain
- **Sleep hours** ka halka positive effect hai, lekin study hours jitna strong nahi
