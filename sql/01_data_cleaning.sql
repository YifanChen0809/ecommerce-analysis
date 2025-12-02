-- 删除
-- 数据清洗
DELETE FROM online_retail
WHERE CustomerID IS NULL;

DELETE FROM online_retail
WHERE Quantity < 0;

DELETE FROM online_retail
WHERE UnitPrice = 0;

DELETE FROM online_retail
WHERE InvoiceDate IS NULL;
