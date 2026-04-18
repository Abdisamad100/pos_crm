# Enterprise POS & CRM (Django + Tailwind)

A comprehensive, modern web-based Point of Sale and Customer Relationship Management system.

## 🚀 Key Features

### 1. Authentication & Roles
- Secure login system for staff and administrators.
- Protected routes and session management.

### 2. Modern Dashboard
- Real-time KPI cards for Revenue, Sales, Customers, and Products.
- Interactive sales analytics chart (Chart.js).
- Recent transaction feed.

### 3. Advanced POS (AJAX)
- **Fast Product Search**: Instant search by Name, SKU, or Barcode without page reloads.
- **Dynamic Cart**: Add, update, and remove items dynamically.
- **Multiple Payment Methods**: Support for Cash, Card, and Mobile Money.
- **Tax Calculation**: Automatic tax calculation based on business settings.
- **Receipt Generation**: Professional, printable thermal-style receipts.

### 4. CRM Module
- **Customer Profiles**: Detailed view of purchase history and interaction logs.
- **Tagging & Segmentation**: VIP, New, Returning, and Inactive segments.
- **Interaction Logs**: Record notes and logs for every customer interaction.

### 5. Inventory Management
- **Stock Tracking**: Automated stock deduction on sales and manual adjustments.
- **Supplier Management**: Maintain a database of product suppliers.
- **Movement Logs**: Full audit trail of all stock ins and outs.

### 6. Reports & Analytics
- **Sales Reports**: Daily revenue breakdown.
- **Top Products**: Identify best-selling items.
- **CSV Export**: Export sales data for external analysis.

### 7. System Settings
- **Business Info**: Customize name, address, and contact details.
- **Tax & Currency**: Configure global tax rates and currency symbols.

---

## 🛠 Setup Instructions

1. **Install Dependencies**:
   ```bash
   sudo pip3 install django django-widget-tweaks django-crispy-forms crispy-tailwind
   ```

2. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

3. **Create Admin User**:
   - Username: `admin`
   - Password: `admin123`
   (Or run `python manage.py createsuperuser`)

4. **Load Demo Data**:
   ```bash
   python manage.py loaddata demo_fixture_v2.json
   ```

5. **Start Server**:
   ```bash
   python manage.py runserver
   ```

## 🖥 Tech Stack
- **Backend**: Django 4.2+
- **Frontend**: Tailwind CSS, Lucide Icons
- **Charts**: Chart.js
- **Database**: SQLite (default)
