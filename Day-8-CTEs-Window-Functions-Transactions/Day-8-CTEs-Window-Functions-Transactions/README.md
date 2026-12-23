# Day 8 – CTEs, Window Functions and Transactions

**Technologies:** SQL Server 2025, MongoDB 8.0, Node.js and the MongoDB Node.js driver.

This project contains the three Hexaware Day 8 assignment sets. SQL scripts create their own databases and sample tables. Run each SQL file in the order shown below.

## Folder structure

```text
Day-8-CTEs-Window-Functions-Transactions/
├── README.md
├── Set-1-Bank-Funds-Transfer/
│   ├── transfer.sql
│   ├── statement_cte.sql
│   ├── transaction.js
│   └── isolation_note.md
├── Set-2-Airline-Seat-Booking/
│   ├── booking_transaction.sql
│   ├── ranking_report.sql
│   ├── booking_txn.js
│   └── explanation.md
└── Set-3-Retail-Inventory-Reservation/
    ├── reservation.sql
    ├── rank_report.sql
    ├── stock_update.js
    └── explanation.md
```

## Requirements

- SQL Server 2025 (SSMS can connect to it).
- MongoDB 8.0 running as a **replica set** for multi-document transactions.
- Node.js and the MongoDB Node.js driver.

Install the driver once from a terminal:

```bash
npm init -y
npm install mongodb
```

For the MongoDB transaction examples, set `MONGODB_URI` to your replica-set connection string. A local replica-set example is:

```text
mongodb://127.0.0.1:27017/?replicaSet=rs0
```

A standalone MongoDB server does not support multi-document transactions. Do not treat a failed transaction on a standalone server as a code failure; configure a replica set first.

## SQL Server execution order

Open SSMS, connect to your SQL Server instance, open the relevant `.sql` file, and press **Execute** (F5).

| Set | First run | Then run |
|---|---|---|
| Bank Funds Transfer | `Set-1-Bank-Funds-Transfer/transfer.sql` | `statement_cte.sql` |
| Airline Seat Booking | `Set-2-Airline-Seat-Booking/booking_transaction.sql` | `ranking_report.sql` |
| Retail Inventory Reservation | `Set-3-Retail-Inventory-Reservation/reservation.sql` | `rank_report.sql` |

Each first script creates and seeds its database. The report script for that set expects the setup script to have been run first.

## Two-session concurrency demonstrations

1. In SSMS, open two query windows connected to the same SQL Server instance.
2. Run the Session 1 block from the relevant Markdown note in window 1.
3. While Session 1 is waiting, run the Session 2 block in window 2.
4. Return to Session 1 and allow it to finish.
5. Query the tables to verify the final state.

The notes describe the expected locking behaviour. These are instructions for a live test; no concurrency test is claimed to have been executed while creating this project.

## MongoDB execution

Run each JavaScript file from a terminal in its own set folder (or provide the relative path):

```bash
node transaction.js
node booking_txn.js
node stock_update.js
```

The scripts use `MONGODB_URI` if set; otherwise they use the local replica-set URI shown above. They create/use their own database and sample documents. Run them against a test database, not production.

## Important transaction notes

- SQL Server `ROLLBACK TRANSACTION savepoint_name` rolls back work after that savepoint while keeping the outer transaction active.
- A SQL Server unique constraint is the final protection against duplicate bookings even if application logic has a race.
- MongoDB transactions add coordination, logging, locking/conflict handling and resource costs. Prefer a single-document atomic update when all related state is in one document.
- The SQL and JavaScript examples are provided for execution and review, but have **not been run against your local SQL Server or MongoDB instance**. Run them in your environment and share any error message if you want help correcting it.
