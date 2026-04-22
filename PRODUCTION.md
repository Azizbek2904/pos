# POS Enterprise Production Deployment Guide

Congratulations! Your POS system is now a full-scale, 11-microservice enterprise platform. This guide explains how to manage, deploy, and scale the system in a production environment.

## 🚀 Deployment Instructions

### 1. Prerequisites
- Docker & Docker Compose installed on your server.
- A public domain (e.g., `pos.yourcompany.uz`).
- Live API keys for QulayPay, Google Gemini, and Telegram.

### 2. Setting up Environment Variables
Edit the `.env` file and replace all placeholders with your live credentials:
```bash
# Example
TELEGRAM_BOT_TOKEN=748291...
QULAYPAY_SECRET_KEY=live_sk_...
```

### 3. Launching the System
Run the following command to build and start all 11 services in the background:
```bash
docker-compose up -d --build
```

---

## 🛠 Management & Operations

### Monitoring Services
To see the status of all services:
```bash
docker-compose ps
```

To view real-time logs for a specific service (e.g., Sales):
```bash
docker-compose logs -f sales-service
```

### Database Backups
To create a backup of your entire POS database:
```bash
docker exec posystem-db-1 pg_dumpall -U postgres > backup_$(date +%F).sql
```

### Accessing Dashboards
- **Management Dashboard**: [http://your-server-ip/](http://your-server-ip/)
- **API Documentation (Swagger)**:
  - Inventory: `http://your-server-ip/api/v1/inventory/docs`
  - Sales: `http://your-server-ip/api/v1/sales/docs`
  - Finance: `http://your-server-ip/api/v1/finance/docs`

---

## 🏗 System Architecture

1.  **Gateway (Nginx)**: The entry point (Traffic controller).
2.  **Identity (Auth)**: Manages users, roles, and branches.
3.  **Billing (SaaS)**: Handles monthly merchant subscriptions and QulayPay.
4.  **Catalog**: Master product list with Barcode and Unit support.
5.  **Inventory**: FIFO Batch management and multi-branch stock levels.
6.  **Sales**: The heart of the POS. Shifts, Held Sales, and Receipts.
7.  **Finance**: Internal accounting (Expenses, P&L, Debt).
8.  **Customer**: CRM & Loyalty points system.
9.  **Supplier**: Procurement and supplier relationships.
10. **Reporting**: Aggregates data for Dashboards and Z-Reports.
11. **AI Service**: Guided business strategy using Google Gemini.
12. **Notification**: Dispatches Telegram/Email alerts.

---

## 🔒 Security Recommendations
- **Change the OS Admin password** of your server.
- **Set up a Firewall (ufw)** to only allow ports 80 (HTTP) and 443 (HTTPS).
- **Use Cloudflare** or similar for DDoS protection and SSL termination.

**Made with 🚀 by Antigravity**
