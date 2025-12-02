-- 查询
-- 总销售额 GMV
SELECT SUM(Quantity * UnitPrice) AS gmv
FROM online_retail;

-- 总订单量
SELECT COUNT(DISTINCT InvoiceNo) AS order_count
FROM online_retail;

-- 平均每单销售额
SELECT 
    SUM(Quantity * UnitPrice) / COUNT(DISTINCT InvoiceNo) AS avg_order_value
FROM online_retail;

-- 按月份统计销售额
SELECT 
    DATE_TRUNC('month', InvoiceDate) AS month,
    SUM(Quantity * UnitPrice) AS monthly_gmv
FROM online_retail
GROUP BY month
ORDER BY month;

-- 用户复购率
SELECT 
    COUNT(*) AS total_users,
    COUNT(*) FILTER (WHERE order_count > 1) AS repeat_users,
    COUNT(*) FILTER (WHERE order_count > 1) * 1.0 / COUNT(*) AS repeat_rate
FROM (
    SELECT CustomerID, COUNT(DISTINCT InvoiceNo) AS order_count
    FROM online_retail
    GROUP BY CustomerID
) t;

-- 热销商品Top10
SELECT Description, SUM(Quantity * UnitPrice) AS gmv
FROM online_retail
GROUP BY Description
ORDER BY gmv DESC
LIMIT 10;


