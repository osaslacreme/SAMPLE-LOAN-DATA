# Loan Data Distribution Visualization

This project provides comprehensive visualizations and analysis of loan application data to understand the distribution of features and their relationships with loan approval status.

## 📁 Project Structure

```
├── loan_data_visualization.ipynb    # Main Jupyter notebook with analysis
├── loan_data_visualization.py       # Python script version
├── create_notebook.py              # Script to generate notebook
├── README.md                        # This file
└── data/
    └── sample_loan_data.csv         # Dataset (located in Downloads folder)
```

## 📊 Dataset Overview

The loan dataset contains the following features:

### Demographic Features
- **Loan_ID**: Unique identifier for each loan application
- **Gender**: Applicant gender (Male/Female)
- **Married**: Marital status (Yes/No)
- **Dependents**: Number of dependents (0, 1, 2, 3+)
- **Education**: Education level (Graduate/Not Graduate)
- **Self_Employed**: Self-employment status (Yes/No)

### Financial Features
- **ApplicantIncome**: Applicant's monthly income
- **CoapplicantIncome**: Co-applicant's monthly income
- **LoanAmount**: Loan amount requested (in thousands)
- **Loan_Amount_Term**: Loan term in months

### Credit & Property Features
- **Credit_History**: Credit history meets guidelines (1.0 = Yes, 0.0 = No)
- **Property_Area**: Property location (Urban/Semiurban/Rural)

### Target Variable
- **Loan_Status**: Loan approval status (Y = Approved, N = Rejected)

## 🚀 Getting Started

### Prerequisites

Ensure you have the following Python libraries installed:

```bash
pip install pandas numpy matplotlib seaborn scipy
```

### Running the Analysis

#### Option 1: Jupyter Notebook (Recommended)
1. Open `loan_data_visualization.ipynb` in Jupyter Notebook or JupyterLab
2. Execute cells sequentially to run the complete analysis
3. All visualizations will be displayed interactively

#### Option 2: Python Script
```bash
python loan_data_visualization.py
```

## 📈 Analysis Sections

### 1. Data Exploration
- Dataset overview and basic statistics
- Missing value analysis
- Data type verification

### 2. Target Variable Analysis
- Loan approval rate distribution
- Pie chart and count plot visualizations

### 3. Demographic Analysis
- Gender distribution
- Marital status patterns
- Education level impact
- Self-employment trends

### 4. Financial Analysis
- Income distributions (Applicant, Coapplicant, Total)
- Loan amount patterns
- Income vs loan status relationships
- Outlier detection with box plots

### 5. Credit & Property Analysis
- Credit history impact on approvals
- Property area distributions
- Geographic patterns in loan approvals

### 6. Correlation Analysis
- Feature correlation heatmap
- Relationship strength with loan status
- Multivariate analysis insights

### 7. Comprehensive Summary
- Key statistics and insights
- Approval rate analysis
- Demographic and financial patterns

## 📋 Key Insights

### Dataset Characteristics
- **Total Records**: 51 loan applications
- **Approval Rate**: ~69% of applications approved
- **Gender Distribution**: Predominantly male applicants
- **Education**: Most applicants are graduates
- **Credit History**: Majority have good credit history

### Financial Patterns
- **Income Range**: Significant variation in applicant incomes
- **Loan Amounts**: Typically range from $17K to $349K
- **Loan Terms**: Most common term is 360 months (30 years)
- **Total Income**: Combined applicant and co-applicant incomes

### Key Findings
1. Credit history is a strong predictor of loan approval
2. Graduate applicants show higher approval rates
3. Urban properties have slightly higher approval rates
4. Income levels vary significantly across applicants
5. Most applicants are married males with good credit history

## 🛠️ Technical Details

### Visualization Libraries
- **Matplotlib**: Basic plotting and customization
- **Seaborn**: Statistical visualizations and advanced plots
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical operations
- **SciPy**: Statistical functions

### Plot Types Used
- Count plots for categorical distributions
- Histograms with KDE for numerical distributions
- Box plots for outlier detection
- Pie charts for proportion visualization
- Heatmaps for correlation analysis
- Scatter plots for relationship visualization

## 📝 Usage Examples

### Custom Analysis
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('path/to/sample_loan_data.csv')

# Create custom visualization
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='Loan_Status', y='ApplicantIncome')
plt.title('Income by Loan Status')
plt.show()
```

### Statistical Summary
```python
# Get approval rate by education
approval_by_education = df.groupby('Education')['Loan_Status'].value_counts(normalize=True)
print(approval_by_education)
```

## 🔧 Customization

### Adding New Visualizations
1. Open the Jupyter notebook
2. Add new cells with your analysis code
3. Use the existing data loading and preprocessing

### Modifying Plots
- Change color palettes: `sns.set_palette("your_palette")`
- Adjust figure sizes: `plt.figure(figsize=(width, height))`
- Add custom titles and labels

## 📚 Data Source

This analysis uses sample loan data typically found in financial analytics and machine learning datasets. The data represents real-world loan application scenarios with various demographic and financial features.

## 🤝 Contributing

Feel free to enhance this analysis by:
- Adding new visualization techniques
- Implementing advanced statistical tests
- Creating predictive models
- Adding interactive dashboards

## 📄 License

This project is provided for educational and analytical purposes. Please ensure compliance with data usage policies when working with real loan data.

## 📞 Support

For questions or issues:
1. Check the Jupyter notebook comments
2. Verify all required libraries are installed
3. Ensure the dataset path is correct
4. Check Python version compatibility (recommended: 3.7+)

---

**Note**: The dataset path in the notebook is set to `C:\Users\hp\Downloads\sample_loan_data.csv`. Update this path if your dataset is located elsewhere.
