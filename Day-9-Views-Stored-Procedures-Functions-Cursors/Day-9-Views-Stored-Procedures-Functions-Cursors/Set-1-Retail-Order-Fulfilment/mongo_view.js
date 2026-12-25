use("RetailFulfilmentMongo");

db.orders.drop();

db.orders.insertMany([
  { orderNo: 1001, status: "Pending", customer: "Arun", amount: 900 },
  { orderNo: 1002, status: "Pending", customer: "Meena", amount: 500 },
  { orderNo: 1003, status: "Completed", customer: "Kumar", amount: 6500 },
  { orderNo: 1004, status: "Shipped", customer: "Arun", amount: 1200 },
  { orderNo: 1005, status: "Completed", customer: "Meena", amount: 750 }
]);

db.order_status_counts.drop();

db.createView(
  "order_status_counts",
  "orders",
  [
    {
      $group: {
        _id: "$status",
        orderCount: { $sum: 1 },
        totalOrderValue: { $sum: "$amount" }
      }
    },
    {
      $project: {
        _id: 0,
        status: "$_id",
        orderCount: 1,
        totalOrderValue: 1
      }
    },
    { $sort: { status: 1 } }
  ]
);

db.order_status_counts.find();
