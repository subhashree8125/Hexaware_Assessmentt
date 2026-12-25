USE RetailFulfilmentDB;
GO

CREATE OR ALTER VIEW dbo.vw_order_summary
AS
SELECT
    o.OrderID,
    c.CustomerName,
    c.City,
    o.OrderDate,
    o.OrderStatus,
    COUNT(ol.OrderLineID) AS LineCount,
    COALESCE(SUM(ol.Quantity), 0) AS TotalQuantity,
    COALESCE(SUM(ol.Quantity * ol.UnitPrice), 0) AS OrderAmount
FROM dbo.Orders AS o
INNER JOIN dbo.Customer AS c ON c.CustomerID = o.CustomerID
LEFT JOIN dbo.OrderLine AS ol ON ol.OrderID = o.OrderID
GROUP BY o.OrderID, c.CustomerName, c.City, o.OrderDate, o.OrderStatus;
GO

CREATE OR ALTER VIEW dbo.vw_low_stock
AS
SELECT ProductID, ProductName, StockQty, SellingPrice
FROM dbo.Product
WHERE StockQty <= 10;
GO

CREATE OR ALTER VIEW dbo.vw_product_stock
AS
SELECT ProductID, ProductName, StockQty
FROM dbo.Product
WHERE StockQty BETWEEN 0 AND 100
WITH CHECK OPTION;
GO

UPDATE dbo.vw_product_stock
SET StockQty = 9
WHERE ProductID = 101;


SELECT * FROM dbo.vw_order_summary ORDER BY OrderID;
SELECT * FROM dbo.vw_low_stock ORDER BY StockQty;
SELECT * FROM dbo.vw_product_stock;
GO
