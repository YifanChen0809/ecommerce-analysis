\# 电商销售数据分析项目（SQL + Python 可视化）



\## 项目背景

本项目基于公开的 Online Retail 电商数据，旨在通过数据分析和可视化，探索用户行为和商品销售趋势，为电商业务提供数据支持和优化建议。



\## 项目目标

\- 数据清洗与预处理

\- 核心电商指标分析：GMV、订单量、客单价、复购率、Top10 商品销售额

\- 使用 Python 可视化分析结果，生成图表报告

\- 了解电商业务指标和数据驱动决策流程



\## 数据来源

\- Online Retail 数据集（Excel 文件）



\## 技术栈

\- \*\*数据库\*\*：PostgreSQL

\- \*\*数据处理\*\*：SQL

\- \*\*可视化\*\*：Python (pandas, matplotlib)

\- \*\*项目管理\*\*：清晰文件夹结构，便于展示和复现



\## 数据处理

\- 清洗空值、负值、异常价格

\- 在 PostgreSQL 中存储清洗后的数据

\- 编写 SQL 查询计算核心指标

\- 核心指标包括：

&nbsp; - 月度 GMV

&nbsp; - Top10 商品销售额

&nbsp; - 用户复购率



\## 指标分析

1\. \*\*月度 GMV 趋势\*\*  

&nbsp;  - 折线图展示每个月销售额变化  

&nbsp;  - 可发现销售高峰月份与促销活动相关



2\. \*\*Top10 热销商品\*\*  

&nbsp;  - 横向柱状图展示销售额最高的商品  

&nbsp;  - 帮助业务识别核心利润来源



3\. \*\*用户复购率\*\*  

&nbsp;  - 饼图展示复购用户占比  

&nbsp;  - 为会员营销策略和用户留存优化提供数据支持



\## 项目结构

ecommerce-analysis/

├── data/ # 原始数据 Excel/CSV

│ └── Online Retail.xlsx

├── sql/ # 数据清洗 \& 业务指标 SQL

│ ├── 01\_data\_cleaning.sql

│ └── 02\_business\_metrics.sql

├── python/ # 可视化脚本

│ └── visualization.py

├── output/ # 图表输出

│ ├── monthly\_gmv\_trend.png

│ ├── top10\_products.png

│ └── repeat\_rate.png

└── README.md # 项目说明



\## 可视化展示

\- \*\*monthly\_gmv\_trend.png\*\*：月度 GMV 趋势折线图  

\- \*\*top10\_products.png\*\*：Top10 商品销售额柱状图  

\- \*\*repeat\_rate.png\*\*：用户复购率饼图  



\## 项目收获

\- 熟练使用 SQL 进行数据清洗和指标计算  

\- 使用 Python 进行数据读取和可视化  

\- 理解电商核心业务指标及数据分析流程  

\- 能将分析结果应用于业务决策和策略优化  



\## 使用方法

1\. 确保 PostgreSQL 已安装并创建数据库 `Online\_Retail\_Database`  

2\. 将 Online Retail 数据导入 PostgreSQL 表 `online\_retail`  

3\. 运行 SQL 脚本计算业务指标  

4\. 修改 `python/visualization.py` 中数据库用户名和密码  

5\. 运行 Python 脚本生成图表，结果保存到 `output/` 文件夹



