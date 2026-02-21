import pandas as pd
import matplotlib.pyplot as plt

#load dataset
df=pd.read_csv("sales_data.csv")

#convert date
df["Data"]=pd.to_datetime(df["Date"])

#Profit & Revenue
df["Revenue"]=df["Quantity"]*df["Price"]
df["Total_Cost"]=df["Quantity"]*df["Cost"]
df["Profit"]=df["Revenue"]-df["Total_Cost"]

#Total revenue & profit
total_revenue=df["Revenue"].sum()
total_profit=df["Profit"].sum()
print("Total Revenue:",total_revenue)
print("\nTotal Profit:",total_profit)

#Top customers
top_customers=df.groupby("Customer")["Revenue"].sum().sort_values(ascending=False)
print("\nTop Customers:\n",top_customers)

#Hight selling products
top_product=df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
print("\nTop Products:\n",top_product)

#Monthly Aanalysis
df["Date"]=pd.to_datetime(df["Date"])
df["Month"]=df["Date"].dt.to_period("M")

#Monthly revenue
monthly_sales=df.groupby("Month")["Revenue"].sum()
print("\nMonthly Sales:\n",monthly_sales)

#Growth Percentage
growth=monthly_sales.pct_change()*100
print("\nGrowth Percentage:\n",growth)

#KPI Summary
print("\n========== KPI Summary ==========\n")
total_orders=df["Order_ID"].nunique()
avg_order_value=df["Revenue"].mean()
profit_margin=(total_profit/total_revenue)*100

print("Total Orders:",total_orders)
print("\nAverage Order Value:",avg_order_value)
print("\nPRofit Margin:",profit_margin)

#Region Performance
region_performance=df.groupby("Region")["Profit"].sum().sort_values(ascending=False)
best_region=region_performance.idxmax()
worst_region=region_performance.idxmin()
print("\nBest Region:",best_region)
print("\nWorst Region:",worst_region)

#Moving Average Trend
moving_avg=monthly_sales.rolling(window=2).mean()
print("Moving Average Trend:",moving_avg)

#Data Visualization
# Sort data properly
monthly_sales = monthly_sales.sort_index()

# Create figure
plt.figure()

# Plot Monthly Revenue
plt.plot(monthly_sales.index.astype(str),
         monthly_sales.values,
         marker="o",
         label="Monthly Revenue")

# Plot Moving Average
plt.plot(monthly_sales.index.astype(str),
         moving_avg.values,
         marker="s",
         linestyle="--",
         label="Moving Average")

# Titles and labels
plt.title("Monthly Revenue Trend Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")

# Show legend
plt.legend()

# Rotate month labels
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

#Exporting dataset into a new excel file
df.to_excel("final_sales_report.xlsx", index=False)
print("\nExcel report generated successfully!")