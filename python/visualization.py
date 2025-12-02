import os
import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

# -------------------------
# 1. 设置路径
# -------------------------
# 获取脚本所在文件夹的上级目录
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
output_dir = os.path.join(base_dir, "output")
os.makedirs(output_dir, exist_ok=True)

# -------------------------
# 2. PostgreSQL 连接配置
# -------------------------
host = "localhost"
port = 5432
database = "Online_Retail_Database"
user = "postgres"      # 改成你的 PostgreSQL 用户名
password = "Yifan0809"   # 改成你的 PostgreSQL 密码

# 使用 SQLAlchemy 创建 Engine
engine = create_engine(f'postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}')

# -------------------------
# 3. SQL 查询
# -------------------------
query_gmv = """
SELECT DATE_TRUNC('month', InvoiceDate) AS month,
       SUM(Quantity * UnitPrice) AS monthly_gmv
FROM online_retail
GROUP BY month
ORDER BY month;
"""

query_top10 = """
SELECT Description, SUM(Quantity * UnitPrice) AS gmv
FROM online_retail
GROUP BY Description
ORDER BY gmv DESC
LIMIT 10;
"""

query_repeat = """
SELECT COUNT(*) AS total_users,
       COUNT(*) FILTER (WHERE order_count > 1) AS repeat_users,
       COUNT(*) FILTER (WHERE order_count > 1) * 1.0 / COUNT(*) AS repeat_rate
FROM (
    SELECT CustomerID, COUNT(DISTINCT InvoiceNo) AS order_count
    FROM online_retail
    GROUP BY CustomerID
) t;
"""

# -------------------------
# 4. 读取数据
# -------------------------
df_gmv = pd.read_sql_query(query_gmv, engine)
df_top10 = pd.read_sql_query(query_top10, engine)
df_repeat = pd.read_sql_query(query_repeat, engine)

# -------------------------
# 5. 可视化
# -------------------------

# 5.1 月度 GMV 趋势折线图
plt.figure(figsize=(10,5))
plt.plot(df_gmv['month'], df_gmv['monthly_gmv'], marker='o')
plt.title('Monthly GMV Trend')
plt.xlabel('Month')
plt.ylabel('GMV')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "monthly_gmv_trend.png"))
plt.show()

# 5.2 Top10 商品销售额柱状图
plt.figure(figsize=(10,6))
plt.barh(df_top10['description'][::-1], df_top10['gmv'][::-1], color='skyblue')
plt.title('Top 10 Selling Products by GMV')
plt.xlabel('GMV')
plt.ylabel('Product')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "top10_products.png"))
plt.show()

# 5.3 用户复购率饼图
repeat_rate = df_repeat['repeat_rate'][0]
non_repeat_rate = 1 - repeat_rate
plt.figure(figsize=(6,6))
plt.pie([repeat_rate, non_repeat_rate], labels=['Repeat Users', 'One-time Users'],
        autopct='%1.1f%%', colors=['orange', 'lightblue'], startangle=140)
plt.title('Customer Repeat Rate')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "repeat_rate.png"))
plt.show()
