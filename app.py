import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Style
sns.set(style='whitegrid')
st.title(" Cross-Platform Media Performance")
# Load the data
df = pd.read_excel("nbc_data2.csv.xlsx")

# Clean / convert columns
df['Post Date'] = pd.to_datetime(df['Post Date'])
df['Views'] = df['Views'].astype(int)
df['Likes'] = df['Likes'].astype(int)
df['Comments'] = df['Comments'].astype(int)
df['Category'] = df['Category'].astype(str)
df['Engagement Rate'] = (df['Likes'] + df['Comments']) / df['Views']

# --- 1. Average Engagement Rate by Platform ---
st.subheader("Average Engagement Rate by Platform")
fig1, ax1 = plt.subplots(figsize=(8,6))
sns.barplot(data=df, x="Platform", y="Engagement Rate", ci=None, ax=ax1)
ax1.set_title('Average Engagement Rate by Platform')
ax1.set_ylabel('Engagement Rate')
ax1.set_xlabel('Platform')
st.pyplot(fig1)

# --- 2. Average Engagement Rate by Category ---
st.subheader("Average Engagement Rate by Category")
fig2, ax2 = plt.subplots(figsize=(8,6))
sns.barplot(data=df, x="Category", y="Engagement Rate", ci=None, ax=ax2)
ax2.set_title('Average Engagement Rate by Category')
ax2.set_ylabel('Engagement Rate')
ax2.set_xlabel('Category')
st.pyplot(fig2)

# --- 3. Engagement Rate Distribution by Platform ---
st.subheader("Engagement Rate Distribution by Platform")
fig3, ax3 = plt.subplots(figsize=(8,6))
sns.boxplot(data=df, x='Platform', y='Engagement Rate', ax=ax3)
ax3.set_title('Engagement Rate Distribution by Platform')
st.pyplot(fig3)

