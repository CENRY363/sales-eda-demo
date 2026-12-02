import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
df = pd.read_csv("sales_data.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# 1.基础清洗：去除重复、标记缺失
df = df.drop_duplicates()
missing_info = df.isnull().sum()
print("缺失数据统计：")
print(missing_info)

# 2.新增年月字段，按月汇总销售额
df["month"] = df["order_date"].dt.to_period("M")
month_sales = df.groupby("month")["sales"].sum().reset_index()
month_sales["month"] = month_sales["month"].astype(str)

# 3.月度环比计算
month_sales["环比增长率(%)"] = month_sales["sales"].pct_change() * 100

print("\n按月销售及环比：")
print(month_sales)

# 4.品类销售额汇总
cate_sales = df.groupby("category")["sales"].sum()
print("\n各品类总销售额：")
print(cate_sales)

# 5.月度销售额柱状图
plt.figure(figsize=(10,4))
plt.bar(month_sales["month"], month_sales["sales"], color="#4892d8")
plt.title("月度销售额统计")
plt.xlabel("月份")
plt.ylabel("销售额")
plt.savefig("month_sales.png", dpi=150, bbox_inches="tight")
plt.close()

# 6.品类占比饼图
plt.figure(figsize=(6,6))
plt.pie(cate_sales, labels=cate_sales.index, autopct="%.1f%%")
plt.title("各品类销售占比")
plt.savefig("category_sales.png", dpi=150, bbox_inches="tight")
plt.close()

print("\n图表生成完成！")
