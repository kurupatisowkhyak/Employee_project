#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#load dataset
df=pd.read_csv("../data/employee_attrition.csv")
df.head()


# In[3]:


# dataset shape
df.shape


# In[4]:


# dataset information
df.info()


# In[5]:


#  statistical summary
df.describe()


# In[6]:


#  check missing values
df.isna().sum()


# In[7]:


# check duplicate records
df.duplicated().sum()


# ## Business Questions
# 1. Which department has the highest employee attrition?
# 2. Which job role has the highest employee attrition?
# 3. Does overtime affect employee attrition?
# 4. Does job satisfaction influence employee attrition?
# 5. What is the relationship between monthly income and employee attrition?

# # TASK-2: Exploratory Data Analysis(EDA)
# 
# ## 1. Summary Statistics

# In[3]:


import pandas as pd
import numpy as np
df=pd.read_csv("../data/employee_attrition.csv")
print("Dataset loaded successfully")
print("Dataset shaoe:",df.shape)


# In[4]:


# Summary Statistics

numeric_df=df.select_dtypes(include="number")
summary = numeric_df.agg([
    "mean",
    "median",
    "min",
    "max",
    "std"
])
summary.round(2)


# # 2. GroupBy Analysis
#  Compare employees across departments and genders using groupby() and agg().

# In[6]:


# Department-wise analysis
department_analysis=df.groupby("Department").agg(
    Employee_Count=("EmployeeNumber","count"),
    Average_Age=("Age","mean"),Average_Income=("MonthlyIncome","mean"))
department_analysis.round(2)


# In[7]:


# Gender-wise analysis
gender_analysis=df.groupby("Gender").agg(
    Employee_Count=("EmployeeNumber","count"),
        Average_Age=("Age","mean"),Average_Income=("MonthlyIncome","mean"))
gender_analysis.round(2)


# ## 3. Correlation Analysis
# Identify relationship between numeric columns using df.corr().

# In[8]:


# calculate correlation between numeric columns
correlation=df.select_dtypes(include="number").corr()
correlation.round(2)


# In[9]:


# Top 3 correlation relactionship
corr_pairs=correlation.where(
    np.triu(np.ones(correlation.shape),
    k=1).astype(bool)
)
top_3=corr_pairs.stack().sort_values(
    key=abs, ascending=False
).head(3)
print("Top 3 correlation relactionship:")
print(top_3)


# ## 4. Business Questions and Answers
# 
# ### Question 1: Which department has the highest employee attrition?

# In[10]:


department_attrition = df.groupby("Department").agg(
    Total_Employees=("Attrition", "count"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
)

department_attrition["Attrition_Rate"] = (
    department_attrition["Attrition_Count"] /
    department_attrition["Total_Employees"] * 100
).round(2)

department_attrition.sort_values(
    "Attrition_Rate", ascending=False
)


# **Answer:** The Sales department has the highest employee attrition rate at 20.63%, with 92 employees leaving out of 446 employees.

# ### Question 2: Which job role has the highest employee attrition?

# In[11]:


role_attrition = df.groupby("JobRole").agg(
    Total_Employees=("Attrition", "count"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
)

role_attrition["Attrition_Rate"] = (
    role_attrition["Attrition_Count"] /
    role_attrition["Total_Employees"] * 100
).round(2)

role_attrition.sort_values(
    "Attrition_Rate", ascending=False
)


# **Answer:** Sales Representatives have the highest employee attrition rate at 39.76%.

# ### Question 3: Does overtime affect employee attrition?

# In[12]:


overtime_analysis = df.groupby("OverTime").agg(
    Total_Employees=("Attrition", "count"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
)

overtime_analysis["Attrition_Rate"] = (
    overtime_analysis["Attrition_Count"] /
    overtime_analysis["Total_Employees"] * 100
).round(2)

overtime_analysis


# **Answer:** Yes, overtime is associated with higher employee attrition. Employees working overtime have a 30.53% attrition rate, compared to 10.44% for employees not working overtime.

# ### Question 4: Does job satisfaction influence employee attrition?

# In[13]:


satisfaction_analysis = df.groupby("JobSatisfaction").agg(
    Total_Employees=("Attrition", "count"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
)

satisfaction_analysis["Attrition_Rate"] = (
    satisfaction_analysis["Attrition_Count"] /
    satisfaction_analysis["Total_Employees"] * 100
).round(2)

satisfaction_analysis


# **Answer:** Employees with job satisfaction level 1 have the highest attrition rate at 22.84%, while employees with level 3 have the lowest rate at 11.33%.

# ### Question 5: What is the relationship between monthly income and employee attrition?

# In[14]:


income_analysis = df.groupby("Attrition").agg(
    Average_Income=("MonthlyIncome", "mean"),
    Median_Income=("MonthlyIncome", "median"),
    Minimum_Income=("MonthlyIncome", "min"),
    Maximum_Income=("MonthlyIncome", "max")
)

income_analysis.round(2)


# **Answer:** Employees who left the company had an average monthly income of 4787.09, compared to 6832.74 for employees who stayed.

# ## 5. Merge Department Budget Table
# 
# Merge employee department analysis with a second department budget table using pd.merge().

# In[15]:


# Create department budget table

department_budget = pd.DataFrame({
    "Department": [
        "Sales",
        "Research & Development",
        "Human Resources"
    ],
    "Annual_Budget": [
        500000,
        800000,
        300000
    ]
})

department_budget


# In[16]:


# Merge department analysis and budget table

merged_data = pd.merge(
    department_analysis,
    department_budget,
    on="Department",
    how="left"
)

merged_data


# ## 6. Bonus: Pivot Table
# Compare employee attrition across departments using pd.pivot_table().

# In[17]:


# create pivot table
pivot_result=pd.pivot_table(
    df,index="Department",
    columns="Attrition",
    values="EmployeeNumber",
    aggfunc="count",
    fill_value=0
)
pivot_result

