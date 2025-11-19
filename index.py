import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# read the CSV file into a DataFrame
df = pd.read_csv('./loan_data.csv')


# Fill missing values with mode for categorical columns
mode_gender = df['Gender'].mode()[0]
df['Gender']= df['Gender'].fillna(mode_gender)

dependent_mode = df['Dependents'].mode()[0]
df['Dependents'] = df['Dependents'].fillna(dependent_mode)

mode_credit = df['Credit_History'].mode()[0]
df['Credit_History'] = df['Credit_History'].fillna(mode_credit)

mode_self = df['Self_Employed'].mode()[0]
df['Self_Employed'] = df['Self_Employed'].fillna(mode_self)

mode_term = df['Loan_Amount_Term'].mode()[0]
df['Loan_Amount_Term'] = df['Loan_Amount_Term'].fillna(mode_term)

# count loan status
loan_status_counts = df['Loan_Status'].value_counts(normalize=True).mul(100).round(2).astype(str)+'%'
# print(loan_status_counts)

# Credit History affect on Loan Status
credit_loan_status = df.groupby('Credit_History')['Loan_Status'].value_counts(normalize=True).mul(100).round(2).astype(str) + '%'

married_loan_status = df.groupby('Married')['Loan_Status'].value_counts(normalize=True).mul(100).round(2).astype(str) + '%'

dependent_loan_status = df.groupby('Dependents')["Loan_Status"].value_counts(normalize=True).mul(100).round(2).astype(str) + '%'

education_loan_status = df.groupby('Education')['Loan_Status'].value_counts(normalize=True).mul(100).round(2).astype(str) + '%'
gender_loan_status = df.groupby('Gender')['Loan_Status'].value_counts(normalize=True).mul(100).round(2).astype(str) + '%'

# convert numeric values into categorical values
income_bins = pd.cut(df['ApplicantIncome'], bins=4)
applicant_income_loan_status = df.groupby(income_bins)['Loan_Status'].value_counts(normalize=True).mul(100).round(2).astype(str) + '%'

# combine two income columns aplicant income and coapplicant income
df['Total_Income'] = df['ApplicantIncome'] + df['CoapplicantIncome']
income_bins_total = pd.cut(df['Total_Income'], bins=4)
total_income_loan_status = df.groupby(income_bins_total)["Loan_Status"].value_counts(normalize=True).mul(100).round(2).astype(str) + '%'
 
property_loan_status = df.groupby('Property_Area')['Loan_Status'].value_counts(normalize=True).mul(100).round(2).astype(str) + '%'

# print(df.info())

def data_rejection_rate (column_name,df_data):
    analysis_df = df_data.groupby(column_name)['Loan_Status'].value_counts(normalize=True).mul(100).round(2).astype(str)+ '%'
    rejection_rate = analysis_df.unstack(fill_value='0%')['N']
    summary = rejection_rate.to_frame(name='Rejection Rate (%)')
    summary['Factor'] = column_name
    summary = summary.reset_index().rename(columns={column_name : 'Category'})
    return summary

factor_list = ['Credit_History', 'Married', 'Dependents', 'Education', 'Gender', 'Property_Area']
all_summaries = []
for factor in factor_list:
    summary_df = data_rejection_rate(factor,df)
    all_summaries.append(summary_df)

master_summary = pd.concat(all_summaries,ignore_index=True)

median_loan_amount = df['LoanAmount'].median()
df['LoanAmount'] = df['LoanAmount'].fillna(median_loan_amount)

loan_amount_table = df.pivot_table(
    values='LoanAmount',
    index='Married',
    columns='Credit_History',
    aggfunc='mean'

)

# apply method

df['Total_Income'] = df['ApplicantIncome'] + df['CoapplicantIncome']

df['Applicant_Tag'] = df.apply(
    lambda row :'Premium' if row['Total_Income'] > 10000 and row['Credit_History'] == 1.0 else 'Stadard',axis=1
)
# print(df['Applicant_Tag'].value_counts())

print("\n--- Sirf Premium Applicants Ka Data ---")

# Boolean Indexing ka istemal
premium_applicants_df = df[df['Applicant_Tag'] == 'Premium']

# Result dikhao
# print(premium_applicants_df)

# Ek aur Logical Check: Dekhte hain ke inki count 5 hi hai ya nahi
# print(f"\nTotal Premium Applicants Rows: {premium_applicants_df.shape[0]}")
premium_unmarried = df[(df['Applicant_Tag'] == 'Premium') & (df['Married'] == 'No')]
print(premium_unmarried)



# make chart numeric for plotting ......

# master_summary['Rejection_Rate (%)'] = master_summary['Rejection Rate (%)'].str.replace('%', '').astype(float)


# plt.figure(figsize=(12, 6)) 


# sns.barplot(
#     x='Category',                 
#     y='Rejection_Rate (%)',        
#     hue='Factor',                   
#     data=master_summary,
#     palette='viridis'               
# )

# plt.title('Loan Application Rejection Risk by Key Applicant Factors', fontsize=16)
# plt.ylabel('Rejection Rate (%)', fontsize=12)
# plt.xlabel('Category', fontsize=12)
# plt.xticks(rotation=45, ha='right') 
# plt.legend(title='Risk Factor')
# plt.grid(axis='y', linestyle='--', alpha=0.7) 
# plt.tight_layout() 

# plt.show() 


