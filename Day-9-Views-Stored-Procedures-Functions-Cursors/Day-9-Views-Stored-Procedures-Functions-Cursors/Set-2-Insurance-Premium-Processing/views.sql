USE InsuranceDB;
GO

CREATE OR ALTER VIEW dbo.vw_policy_due
AS
SELECT
    p.PolicyID,
    c.CustomerName,
    c.Phone,
    c.Email,
    p.AgentID,
    p.DueDate,
    p.Premium,
    p.PolicyStatus
FROM dbo.Policy AS p
INNER JOIN dbo.Customer AS c ON c.CustomerID = p.CustomerID
WHERE p.DueDate >= CAST(GETDATE() AS DATE)
  AND p.DueDate <= DATEADD(DAY, 30, CAST(GETDATE() AS DATE));
GO

SELECT * FROM dbo.vw_policy_due ORDER BY DueDate;
GO
