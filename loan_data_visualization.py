# Loan Data Distribution Visualization
# This script analyzes and visualizes the distribution of features in the loan dataset

# Import necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualization
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Display settings
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Load the dataset
df = pd.read_csv(r'C:\Users\hp\Downloads\sample_loan_data.csv')

# Display basic information about the dataset
print(f"Dataset Shape: {df.shape}")
print(f"\nDataset Info:")
df.info()
print(f"\nFirst 5 rows:")
print(df.head())

# Check for missing values
print("\nMissing Values:")
missing_values = df.isnull().sum()
missing_percentage = (missing_values / len(df)) * 100
missing_df = pd.DataFrame({
    'Count': missing_values,
    'Percentage': missing_percentage
})
print(missing_df[missing_df['Count'] > 0])

# Basic statistics for numerical columns
print(f"\nNumerical Features Statistics:")
print(df.describe())

# 1. Target Variable Distribution (Loan_Status)
plt.figure(figsize=(12, 5))

# Count plot
plt.subplot(1, 2, 1)
ax = sns.countplot(data=df, x='Loan_Status')
plt.title('Loan Status Distribution')
plt.xlabel('Loan Status')
plt.ylabel('Count')

# Add percentage labels
total = len(df)
for p in ax.patches:
    percentage = f'{100 * p.get_height() / total:.1f}%'
    ax.annotate(percentage, (p.get_x() + p.get_width() / 2, p.get_height()),
                ha='center', va='bottom')

# Pie chart
plt.subplot(1, 2, 2)
loan_status_counts = df['Loan_Status'].value_counts()
plt.pie(loan_status_counts.values, labels=loan_status_counts.index, autopct='%1.1f%%',
        startangle=90, colors=['lightcoral', 'lightgreen'])
plt.title('Loan Status Proportion')

plt.tight_layout()
plt.show()

print(f"Loan Status Distribution:")
print(df['Loan_Status'].value_counts())

# 2. Demographic Features Distribution
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# Gender Distribution
sns.countplot(data=df, x='Gender', ax=axes[0, 0])
axes[0, 0].set_title('Gender Distribution')
axes[0, 0].set_xlabel('Gender')
axes[0, 0].set_ylabel('Count')

# Married Status
sns.countplot(data=df, x='Married', ax=axes[0, 1])
axes[0, 1].set_title('Marital Status Distribution')
axes[0, 1].set_xlabel('Married')
axes[0, 1].set_ylabel('Count')

# Education Level
sns.countplot(data=df, x='Education', ax=axes[1, 0])
axes[1, 0].set_title('Education Level Distribution')
axes[1, 0].set_xlabel('Education')
axes[1, 0].set_ylabel('Count')

# Self Employed Status
sns.countplot(data=df, x='Self_Employed', ax=axes[1, 1])
axes[1, 1].set_title('Self Employment Distribution')
axes[1, 1].set_xlabel('Self Employed')
axes[1, 1].set_ylabel('Count')

plt.tight_layout()
plt.show()

# Print distribution statistics
print("Demographic Features Distribution:")
print(f"Gender: {df['Gender'].value_counts().to_dict()}")
print(f"Married: {df['Married'].value_counts().to_dict()}")
print(f"Education: {df['Education'].value_counts().to_dict()}")
print(f"Self Employed: {df['Self_Employed'].value_counts().to_dict()}")

# 3. Numerical Features Distribution
numerical_features = ['ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 'Loan_Amount_Term']

fig, axes = plt.subplots(2, 2, figsize=(15, 12))
axes = axes.ravel()

for i, feature in enumerate(numerical_features):
    # Histogram with KDE
    sns.histplot(data=df, x=feature, kde=True, ax=axes[i])
    axes[i].set_title(f'{feature} Distribution')
    axes[i].set_xlabel(feature)
    axes[i].set_ylabel('Frequency')
    
    # Add statistics text
    mean_val = df[feature].mean()
    median_val = df[feature].median()
    std_val = df[feature].std()
    axes[i].axvline(mean_val, color='red', linestyle='--', alpha=0.8, label=f'Mean: {mean_val:.2f}')
    axes[i].axvline(median_val, color='green', linestyle='--', alpha=0.8, label=f'Median: {median_val:.2f}')
    axes[i].legend()

plt.tight_layout()
plt.show()

# Box plots for outlier detection
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
axes = axes.ravel()

for i, feature in enumerate(numerical_features):
    sns.boxplot(data=df, y=feature, ax=axes[i])
    axes[i].set_title(f'{feature} Box Plot')
    axes[i].set_ylabel(feature)

plt.tight_layout()
plt.show()

# 4. Categorical Features Distribution
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# Dependents Distribution
sns.countplot(data=df, x='Dependents', ax=axes[0, 0])
axes[0, 0].set_title('Number of Dependents Distribution')
axes[0, 0].set_xlabel('Dependents')
axes[0, 0].set_ylabel('Count')

# Credit History Distribution
sns.countplot(data=df, x='Credit_History', ax=axes[0, 1])
axes[0, 1].set_title('Credit History Distribution')
axes[0, 1].set_xlabel('Credit History')
axes[0, 1].set_ylabel('Count')

# Property Area Distribution
sns.countplot(data=df, x='Property_Area', ax=axes[1, 0])
axes[1, 0].set_title('Property Area Distribution')
axes[1, 0].set_xlabel('Property Area')
axes[1, 0].set_ylabel('Count')

# Loan Status by Property Area
sns.countplot(data=df, x='Property_Area', hue='Loan_Status', ax=axes[1, 1])
axes[1, 1].set_title('Loan Status by Property Area')
axes[1, 1].set_xlabel('Property Area')
axes[1, 1].set_ylabel('Count')

plt.tight_layout()
plt.show()

# Print distribution statistics
print("Categorical Features Distribution:")
print(f"Dependents: {df['Dependents'].value_counts().to_dict()}")
print(f"Credit History: {df['Credit_History'].value_counts().to_dict()}")
print(f"Property Area: {df['Property_Area'].value_counts().to_dict()}")

# 5. Income Analysis
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# Applicant Income vs Loan Status
sns.boxplot(data=df, x='Loan_Status', y='ApplicantIncome', ax=axes[0, 0])
axes[0, 0].set_title('Applicant Income by Loan Status')
axes[0, 0].set_xlabel('Loan Status')
axes[0, 0].set_ylabel('Applicant Income')

# Coapplicant Income vs Loan Status
sns.boxplot(data=df, x='Loan_Status', y='CoapplicantIncome', ax=axes[0, 1])
axes[0, 1].set_title('Coapplicant Income by Loan Status')
axes[0, 1].set_xlabel('Loan Status')
axes[0, 1].set_ylabel('Coapplicant Income')

# Total Income (Applicant + Coapplicant)
df['TotalIncome'] = df['ApplicantIncome'] + df['CoapplicantIncome']
sns.boxplot(data=df, x='Loan_Status', y='TotalIncome', ax=axes[1, 0])
axes[1, 0].set_title('Total Income by Loan Status')
axes[1, 0].set_xlabel('Loan Status')
axes[1, 0].set_ylabel('Total Income')

# Income Distribution by Education
sns.boxplot(data=df, x='Education', y='TotalIncome', ax=axes[1, 1])
axes[1, 1].set_title('Total Income by Education Level')
axes[1, 1].set_xlabel('Education')
axes[1, 1].set_ylabel('Total Income')

plt.tight_layout()
plt.show()

# Income statistics
print("Income Statistics:")
print(f"Applicant Income - Mean: ${df['ApplicantIncome'].mean():.2f}, Median: ${df['ApplicantIncome'].median():.2f}")
print(f"Coapplicant Income - Mean: ${df['CoapplicantIncome'].mean():.2f}, Median: ${df['CoapplicantIncome'].median():.2f}")
print(f"Total Income - Mean: ${df['TotalIncome'].mean():.2f}, Median: ${df['TotalIncome'].median():.2f}")

# 6. Loan Amount Analysis
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# Loan Amount vs Loan Status
sns.boxplot(data=df, x='Loan_Status', y='LoanAmount', ax=axes[0, 0])
axes[0, 0].set_title('Loan Amount by Loan Status')
axes[0, 0].set_xlabel('Loan Status')
axes[0, 0].set_ylabel('Loan Amount')

# Loan Amount by Property Area
sns.boxplot(data=df, x='Property_Area', y='LoanAmount', ax=axes[0, 1])
axes[0, 1].set_title('Loan Amount by Property Area')
axes[0, 1].set_xlabel('Property Area')
axes[0, 1].set_ylabel('Loan Amount')

# Loan Amount Term Distribution
sns.countplot(data=df, x='Loan_Amount_Term', ax=axes[1, 0])
axes[1, 0].set_title('Loan Amount Term Distribution')
axes[1, 0].set_xlabel('Loan Amount Term (months)')
axes[1, 0].set_ylabel('Count')
axes[1, 0].tick_params(axis='x', rotation=45)

# Loan Amount vs Income scatter plot
sns.scatterplot(data=df, x='TotalIncome', y='LoanAmount', hue='Loan_Status', ax=axes[1, 1])
axes[1, 1].set_title('Loan Amount vs Total Income')
axes[1, 1].set_xlabel('Total Income')
axes[1, 1].set_ylabel('Loan Amount')

plt.tight_layout()
plt.show()

# Loan statistics
print("Loan Statistics:")
print(f"Loan Amount - Mean: ${df['LoanAmount'].mean():.2f}, Median: ${df['LoanAmount'].median():.2f}")
print(f"Loan Amount Term - Mean: {df['Loan_Amount_Term'].mean():.1f} months, Median: {df['Loan_Amount_Term'].median():.1f} months")

# 7. Correlation Analysis
# Correlation matrix for numerical features
numerical_cols = ['ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 'Loan_Amount_Term', 'Credit_History', 'TotalIncome']
correlation_matrix = df[numerical_cols].corr()

# Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
            square=True, fmt='.2f', linewidths=0.5)
plt.title('Correlation Matrix of Numerical Features')
plt.tight_layout()
plt.show()

# Print correlation with Loan Status (after encoding)
df_encoded = df.copy()
df_encoded['Loan_Status_Numeric'] = df_encoded['Loan_Status'].map({'Y': 1, 'N': 0})
df_encoded['Gender_Numeric'] = df_encoded['Gender'].map({'Male': 1, 'Female': 0})
df_encoded['Married_Numeric'] = df_encoded['Married'].map({'Yes': 1, 'No': 0})
df_encoded['Education_Numeric'] = df_encoded['Education'].map({'Graduate': 1, 'Not Graduate': 0})
df_encoded['Self_Employed_Numeric'] = df_encoded['Self_Employed'].map({'Yes': 1, 'No': 0})

print("Correlation with Loan Status:")
numeric_cols_with_target = ['ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 'Loan_Amount_Term', 
                           'Credit_History', 'TotalIncome', 'Gender_Numeric', 'Married_Numeric', 
                           'Education_Numeric', 'Self_Employed_Numeric']
correlations = df_encoded[numeric_cols_with_target].corrwith(df_encoded['Loan_Status_Numeric'])
print(correlations.sort_values(ascending=False))

# 8. Summary Statistics and Insights
# Generate comprehensive summary
print("=" * 50)
print("LOAN DATA DISTRIBUTION SUMMARY")
print("=" * 50)

print(f"\nDataset Overview:")
print(f"- Total Records: {len(df)}")
print(f"- Total Features: {df.shape[1]}")
print(f"- Loan Approval Rate: {(df['Loan_Status'] == 'Y').sum() / len(df) * 100:.1f}%")

print(f"\nDemographics:")
print(f"- Male Applicants: {(df['Gender'] == 'Male').sum() / len(df) * 100:.1f}%")
print(f"- Married Applicants: {(df['Married'] == 'Yes').sum() / len(df) * 100:.1f}%")
print(f"- Graduate Applicants: {(df['Education'] == 'Graduate').sum() / len(df) * 100:.1f}%")
print(f"- Self Employed: {(df['Self_Employed'] == 'Yes').sum() / len(df) * 100:.1f}%")

print(f"\nFinancial Summary:")
print(f"- Average Applicant Income: ${df['ApplicantIncome'].mean():.2f}")
print(f"- Average Total Income: ${df['TotalIncome'].mean():.2f}")
print(f"- Average Loan Amount: ${df['LoanAmount'].mean():.2f}")
print(f"- Average Loan Term: {df['Loan_Amount_Term'].mean():.1f} months")

print(f"\nCredit Profile:")
print(f"- Good Credit History: {(df['Credit_History'] == 1.0).sum() / len(df) * 100:.1f}%")
print(f"- Urban Properties: {(df['Property_Area'] == 'Urban').sum() / len(df) * 100:.1f}%")
print(f"- Rural Properties: {(df['Property_Area'] == 'Rural').sum() / len(df) * 100:.1f}%")
print(f"- Semiurban Properties: {(df['Property_Area'] == 'Semiurban').sum() / len(df) * 100:.1f}%")

print(f"\nKey Insights:")
print(f"1. Most applicants are male, married, and graduates")
print(f"2. The majority have good credit history")
print(f"3. Loan amounts typically range from ${df['LoanAmount'].min():.0f} to ${df['LoanAmount'].max():.0f}")
print(f"4. Most loans have a 360-month term")
print(f"5. There's significant variation in income levels")

print("=" * 50)

print("\nVisualization complete! All plots have been displayed.")
