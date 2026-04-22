const branchData = {
    "all": {
        revenue: "45,200,000 UZS",
        profit: "12,850,000 UZS",
        debt: "15,600,000 UZS",
        alerts: "14",
        chart: [40, 60, 80, 50, 90, 70],
        sales: [
            { id: "#R-2401", customer: "Ali Farhodov", amount: "150,000 UZS", method: "Naqd" },
            { id: "#R-2402", customer: "Otabek Toshov", amount: "420,000 UZS", method: "Karta" }
        ]
    },
    "branch-1": {
        revenue: "15,500,000 UZS",
        profit: "4,200,000 UZS",
        debt: "4,800,000 UZS",
        alerts: "8",
        chart: [30, 40, 50, 45, 60, 55],
        sales: [
            { id: "#R-1101", customer: "Vali Ergashev", amount: "85,000 UZS", method: "Naqd" }
        ]
    },
    "branch-2": {
        revenue: "18,200,000 UZS",
        profit: "5,150,000 UZS",
        debt: "7,200,000 UZS",
        alerts: "2",
        chart: [50, 70, 60, 80, 75, 85],
        sales: [
            { id: "#R-2201", customer: "Sardor Alimov", amount: "210,000 UZS", method: "Karta" }
        ]
    },
    "branch-3": {
        revenue: "11,500,000 UZS",
        profit: "3,500,000 UZS",
        debt: "3,600,000 UZS",
        alerts: "4",
        chart: [20, 30, 40, 25, 35, 30],
        sales: [
            { id: "#R-3301", customer: "Javohir Karimov", amount: "55,000 UZS", method: "Naqd" }
        ]
    }
};

// Fetch user from localStorage or default to guest
const currentUser = JSON.parse(localStorage.getItem('user')) || {
    role: "GUEST",
    branchId: null
};

function initApp() {
    if (currentUser.role === "GUEST") {
        window.location.href = 'login.html';
        return;
    }

    if (currentUser.role === "CASHIER") {
        // Hide branch switcher for employees
        const branchSelector = document.querySelector('.branch-selector');
        if (branchSelector) branchSelector.style.display = 'none';
        
        // Force their assigned branch
        const branchSelect = document.getElementById('branch-select');
        if (branchSelect) {
            branchSelect.value = currentUser.branchId;
            updateBranchData();
        }
    }
    
    // Update Profile UI
    document.querySelector('.user-info .name').innerText = currentUser.username;
    document.querySelector('.user-info .role').innerText = currentUser.role === 'ADMIN' ? 'Kampaniya Admini' : 'Filial Xodimi';
}

function updateBranchData() {
    const branch = document.getElementById('branch-select').value;
    const data = branchData[branch];

    // Update stats
    document.getElementById('stat-revenue').innerText = data.revenue;
    document.getElementById('stat-profit').innerText = data.profit;
    document.getElementById('stat-debt').innerText = data.debt;
    document.getElementById('stat-alerts').innerText = data.alerts;

    // Red Alert Logic
    const alertCard = document.querySelector('.stat-card.alerts');
    if (parseInt(data.alerts) > 5) {
        alertCard.classList.add('red-alert');
    } else {
        alertCard.classList.remove('red-alert');
    }

    // Update chart
    const chart = document.getElementById('sales-chart');
    chart.innerHTML = '';
    data.chart.forEach(val => {
        const bar = document.createElement('div');
        bar.className = 'bar';
        bar.style.height = val + '%';
        chart.appendChild(bar);
    });

    // Update sales table
    const tableBody = document.getElementById('recent-sales-body');
    tableBody.innerHTML = '';
    data.sales.forEach(sale => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${sale.id}</td>
            <td>${sale.customer}</td>
            <td>${sale.amount}</td>
            <td>${sale.method}</td>
            <td><span class="status-done">Bajarildi</span></td>
        `;
        tableBody.appendChild(row);
    });
}

function showView(view) {
    const mainView = document.getElementById('main-view');
    
    // Update active nav link
    document.querySelectorAll('nav a').forEach(a => a.classList.remove('active'));
    event.target.classList.add('active');

    if (view === 'registers') {
        renderRegistersView();
    } else if (view === 'employees') {
        renderEmployeesView();
    } else {
        // Just reload dashboard for others (mock)
        location.reload(); 
    }
}

function renderRegistersView() {
    const branch = document.getElementById('branch-select').value;
    const mainView = document.getElementById('main-view');
    
    let html = `
        <h3>Kassalar Holati - ${branch === 'all' ? 'Barcha Filiallar' : branch}</h3>
        <section class="stats-grid">
            <div class="stat-card glass">
                <p class="label">Kassa 1 (Asosiy)</p>
                <h2 class="value">Aktiv</h2>
                <p class="trend up">Smena ochiq</p>
                <button class="action-btn">Hisobot</button>
            </div>
            <div class="stat-card glass">
                <p class="label">Kassa 2</p>
                <h2 class="value">Yopiq</h2>
                <p class="trend down">Smena yopiq</p>
                <button class="action-btn">Hisobot</button>
            </div>
            <div class="stat-card glass">
                <p class="label">Kassa 3 (Zaxira)</p>
                <h2 class="value">Aktiv</h2>
                <p class="trend up">Smena ochiq</p>
                <button class="action-btn">Hisobot</button>
            </div>
        </section>
        
        <style>
            .action-btn {
                background: var(--primary);
                border: none;
                color: var(--bg-color);
                padding: 8px 15px;
                border-radius: 10px;
                font-weight: 600;
                margin-top: 15px;
                cursor: pointer;
            }
        </style>
    `;
    mainView.innerHTML = html;
}

function renderEmployeesView() {
    const mainView = document.getElementById('main-view');
    mainView.innerHTML = `
        <div class="header-row" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 2rem;">
            <h3>Xodimlar Boshqaruvi</h3>
            <button class="action-btn" onclick="alert('Yangi xodim qo\\'shish oynasi')">+ Yangi Xodim</button>
        </div>
        <div class="glass" style="padding: 0;">
            <table>
                <thead>
                    <tr>
                        <th>F.I.SH</th>
                        <th>Login</th>
                        <th>Filial</th>
                        <th>Rol</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Olimov Jamshid</td>
                        <td>jamshid_pos</td>
                        <td>Do'kon 1</td>
                        <td>Kassir</td>
                        <td><span class="status-done">Aktiv</span></td>
                    </tr>
                    <tr>
                        <td>Karimova Nilufar</td>
                        <td>nilufar_pos</td>
                        <td>Do'kon 2</td>
                        <td>Kassir</td>
                        <td><span class="status-done">Aktiv</span></td>
                    </tr>
                </tbody>
            </table>
        </div>
    `;
}

window.onload = initApp;
