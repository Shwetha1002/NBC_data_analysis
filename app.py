import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Cross-Platform Media Performance", layout="wide")
sns.set(style='whitegrid')
st.title("NBC Cross-Platform Media Performance")

# Load the data
df = pd.read_excel("nbc_data2.csv.xlsx")

# Clean / convert columns
df['Post Date'] = pd.to_datetime(df['Post Date'])
df['Views'] = df['Views'].astype(int)
df['Likes'] = df['Likes'].astype(int)
df['Comments'] = df['Comments'].astype(int)
df['Platform'] = df['Platform'].astype(str)
df['Category'] = df['Category'].astype(str)
df['Engagement Rate'] = (df['Likes'] + df['Comments']) / df['Views']

# --- Sidebar filters ---
st.sidebar.header("Filters")
all_platforms = sorted(df['Platform'].unique())
all_categories = sorted(df['Category'].unique())

platforms = st.sidebar.multiselect("Platform", all_platforms, default=all_platforms)
categories = st.sidebar.multiselect("Category", all_categories, default=all_categories)
date_range = st.sidebar.date_input(
    "Post date",
    value=(df['Post Date'].min().date(), df['Post Date'].max().date())
)

df = df[df['Platform'].isin(platforms) & df['Category'].isin(categories)]
if len(date_range) == 2:
    start, end = date_range
    df = df[(df['Post Date'].dt.date >= start) & (df['Post Date'].dt.date <= end)]

if df.empty:
    st.warning("No posts match these filters.")
    st.stop()

# --- Summary cards ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Posts", f"{len(df):,}")
c2.metric("Total Views", f"{df['Views'].sum():,}")
c3.metric("Likes + Comments", f"{(df['Likes'] + df['Comments']).sum():,}")
c4.metric("Avg Engagement Rate", f"{df['Engagement Rate'].mean():.2%}")

best = df.groupby('Platform')['Engagement Rate'].mean().idxmax()
st.info(f"Highest average engagement rate: {best}")

tab1, tab2, tab3 = st.tabs(["Overview", "Trends", "Top Posts"])

# --- Tab 1: your original charts ---
with tab1:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Average Engagement Rate by Platform")
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        sns.barplot(data=df, x="Platform", y="Engagement Rate", errorbar=None, ax=ax1)
        st.pyplot(fig1)

    with col2:
        st.subheader("Average Engagement Rate by Category")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        sns.barplot(data=df, x="Category", y="Engagement Rate", errorbar=None, ax=ax2)
        st.pyplot(fig2)

    st.subheader("Engagement Rate Distribution by Platform")
    fig3, ax3 = plt.subplots(figsize=(12, 4))
    sns.boxplot(data=df, x='Platform', y='Engagement Rate', ax=ax3)
    st.pyplot(fig3)

# --- Tab 2: trend over time ---
with tab2:
    st.subheader("Average Engagement Rate Over Time")
    monthly = df.groupby(['Platform', pd.Grouper(key='Post Date', freq='MS')])['Engagement Rate'].mean().reset_index()
    fig4, ax4 = plt.subplots(figsize=(12, 4))
    sns.lineplot(data=monthly, x='Post Date', y='Engagement Rate', hue='Platform', marker='o', ax=ax4)
    st.pyplot(fig4)

# --- Tab 3: best posts ---
with tab3:
    st.subheader("Top 10 Posts by Engagement Rate")
    top = df.sort_values('Engagement Rate', ascending=False).head(10)
    st.dataframe(top)

