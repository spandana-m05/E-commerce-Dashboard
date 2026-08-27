import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Page Configuration
st.set_page_config(page_title="E-Commerce Dashboard", layout="wide")

# Dashboard Title
st.title("🛒 E-Commerce Sales Performance Dashboard")

# Load Dataset
df = pd.read_csv("ecommerce_dashboard.csv")

# Dataset Preview
st.subheader("📂 Dataset Preview")
st.write(df.head())

# Convert Date Column
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

# =========================
# KPI SECTION
# =========================

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order_ID'].nunique()
average_order_value = total_sales / total_orders

st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"${total_sales:,.2f}")
col2.metric("📈 Total Profit", f"${total_profit:,.2f}")
col3.metric("🛍 Total Orders", total_orders)
col4.metric("🛒 Avg Order Value", f"${average_order_value:,.2f}")

# =========================
# SALES BY CATEGORY
# =========================

st.subheader("📦 Sales by Category")

category_sales = df.groupby('Category')['Sales'].sum()

fig1, ax1 = plt.subplots()

category_sales.plot(kind='bar', ax=ax1)

plt.xlabel("Category")
plt.ylabel("Sales")
plt.title("Sales by Category")

st.pyplot(fig1)

# =========================
# MONTHLY SALES TREND
# =========================

st.subheader("📅 Monthly Sales Trend")

monthly_sales = df.groupby(df['Order_Date'].dt.month)['Sales'].sum()

fig2, ax2 = plt.subplots()

monthly_sales.plot(kind='line', marker='o', ax=ax2)

plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Trend")

st.pyplot(fig2)

# =========================
# TOP 5 PRODUCTS
# =========================

st.subheader("🏆 Top 5 Highest Selling Products")

top_products = df.groupby('Product_Name')['Sales'].sum().sort_values(ascending=False).head(5)

fig3, ax3 = plt.subplots()

top_products.plot(kind='barh', ax=ax3)

plt.xlabel("Sales")
plt.ylabel("Products")
plt.title("Top 5 Products")

st.pyplot(fig3)

# =========================
# STATE-WISE PROFIT
# =========================

st.subheader("🌍 State-wise Profit Analysis")

state_profit = df.groupby('State')['Profit'].sum().sort_values(ascending=False).head(10)

fig4, ax4 = plt.subplots()

state_profit.plot(
    kind='pie',
    autopct='%1.1f%%',
    startangle=140,
    pctdistance=0.85,
    labeldistance=1.15,
    wedgeprops={'width':0.4},
    ax=ax4
)

plt.ylabel("")
plt.title("Top 10 States by Profit")

st.pyplot(fig4)

# =========================
# PAYMENT MODE DISTRIBUTION
# =========================

st.subheader("💳 Payment Mode Distribution")

payment_mode = df.groupby('Payment_Mode')['Sales'].sum()

fig5, ax5 = plt.subplots()

payment_mode.plot(kind='pie', autopct='%1.1f%%', ax=ax5)

plt.ylabel("")
plt.title("Payment Mode Distribution")

st.pyplot(fig5)

# =========================
# QUANTITY SOLD BY CATEGORY
# =========================

st.subheader("📦 Quantity Sold by Category")

quantity_category = df.groupby('Category')['Quantity'].sum()

fig6, ax6 = plt.subplots()

quantity_category.plot(kind='bar', ax=ax6)

plt.xlabel("Category")
plt.ylabel("Quantity Sold")
plt.title("Quantity Sold by Category")

st.pyplot(fig6)

# =========================
# SALES VS PROFIT SCATTER
# =========================

st.subheader("📊 Sales vs Profit Scatter Plot")

fig7, ax7 = plt.subplots()

sns.scatterplot(data=df, x='Sales', y='Profit', ax=ax7)

plt.title("Sales vs Profit")

st.pyplot(fig7)

# =========================
# BEST PERFORMING CATEGORY
# =========================

st.subheader("🔥 Best Performing Category")

best_category = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)

fig8, ax8 = plt.subplots()

best_category.plot(kind='bar', color='green', ax=ax8)

plt.xlabel("Category")
plt.ylabel("Profit")
plt.title("Best Performing Category")

st.pyplot(fig8)

# =========================
# DAILY ORDERS TREND
# =========================

st.subheader("📅 Daily Orders Trend")

daily_orders = df.groupby(df['Order_Date'].dt.day)['Order_ID'].count()

fig9, ax9 = plt.subplots()

daily_orders.plot(kind='line', marker='o', ax=ax9)

plt.xlabel("Day")
plt.ylabel("Orders")
plt.title("Daily Orders Trend")

st.pyplot(fig9)

# =========================
# LOSS MAKING PRODUCTS
# =========================

st.subheader("📉 Loss-making Products")

loss_products = df.groupby('Product_Name')['Profit'].sum().sort_values().head(10)

fig10, ax10 = plt.subplots()

loss_products.plot(kind='barh', color='red', ax=ax10)

plt.xlabel("Loss")
plt.ylabel("Products")
plt.title("Top 10 Loss-making Products")

st.pyplot(fig10)

# =========================
# CORRELATION HEATMAP
# =========================

st.subheader("🔥 Correlation Heatmap")

fig11, ax11 = plt.subplots()

sns.heatmap(
    df[['Sales', 'Profit', 'Quantity']].corr(),
    annot=True,
    cmap='coolwarm',
    ax=ax11
)

plt.title("Correlation Heatmap")

st.pyplot(fig11)

# Footer
st.write("✅ Dashboard Created Using Python, Streamlit & Data Visualization")