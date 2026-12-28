
// Check whether the user is logged in
const token = localStorage.getItem("access_token");

if (!token) {
    window.location.href = "login.html";
}


const API_BASE_URL = "http://127.0.0.1:8000";

// Check whether the backend is running
async function checkBackend() {
    try {
        const response = await fetch(`${API_BASE_URL}/`);

        if (!response.ok) {
            throw new Error("Backend is not responding");
        }

        const data = await response.json();

        console.log("Backend connected:", data.message);

    } catch (error) {
        console.error("Backend connection failed:", error.message);
    }
}

checkBackend();

// Fetch expenses from backend
async function loadExpenses() {
    const expenseList = document.getElementById("expense-list");

    try {
        const response = await fetch(`${API_BASE_URL}/expenses/`, {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (response.status === 401) {
            localStorage.removeItem("access_token");
            window.location.href = "login.html";
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to fetch expenses");
        }

        const expenses = await response.json();

        expenseList.innerHTML = "";

        if (expenses.length === 0) {
            expenseList.innerHTML = `
                <tr>
                    <td colspan="4">No expenses found.</td>
                </tr>
            `;
            return;
        }

        expenses.forEach(expense => {
            const row = document.createElement("tr");

            const title = document.createElement("td");
            title.textContent = expense.title;

            const category = document.createElement("td");
            category.textContent = expense.category;

            const amount = document.createElement("td");
            amount.textContent = `₹${Number(expense.amount).toFixed(2)}`;

            const date = document.createElement("td");
            date.textContent = expense.date;

            row.append(title, category, amount, date);
            expenseList.appendChild(row);
        });

    } catch (error) {
        console.error("Expense loading error:", error);
        expenseList.innerHTML = `
            <tr>
                <td colspan="4">Unable to load expenses.</td>
            </tr>
        `;
    }
}

// Load expenses when dashboard opens
loadExpenses();



async function loadDashboardSummary() {
    try {
        const response = await fetch(`${API_BASE_URL}/expenses/summary`, {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (response.status === 401) {
            localStorage.removeItem("access_token");
            window.location.href = "login.html";
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to fetch dashboard summary");
        }

        const summary = await response.json();

        // Display total expenses
        document.getElementById("total-expenses").textContent =
            `₹${Number(summary.total_amount).toFixed(2)}`;

        // Display total transactions
        document.getElementById("total-transactions").textContent =
            summary.total_expenses;

        // Fetch all expenses using pagination
        let expenses = [];
        let skip = 0;
        const pageSize = 10;

        while (true) {
            const expensesResponse = await fetch(
                `${API_BASE_URL}/expenses/?skip=${skip}&limit=${pageSize}`,
                {
                    headers: {
                        "Authorization": `Bearer ${token}`
                    }
                }
            );

            if (expensesResponse.status === 401) {
                localStorage.removeItem("access_token");
                window.location.href = "login.html";
                return;
            }

            if (!expensesResponse.ok) {
                throw new Error("Unable to fetch expenses");
            }

            const pageExpenses = await expensesResponse.json();

            expenses.push(...pageExpenses);

            if (pageExpenses.length < pageSize) {
                break;
            }

            skip += pageSize;
        }

        // Calculate current month's spending
        const currentMonth = new Date().getMonth();
        const currentYear = new Date().getFullYear();

        const monthlyTotal = expenses.reduce((total, expense) => {
            const expenseDate = new Date(
                expense.date + "T00:00:00"
            );

            if (
                expenseDate.getMonth() === currentMonth &&
                expenseDate.getFullYear() === currentYear
            ) {
                return total + Number(expense.amount);
            }

            return total;
        }, 0);

        document.getElementById("monthly-expenses").textContent =
            `₹${monthlyTotal.toFixed(2)}`;

    } catch (error) {
        console.error("Dashboard summary error:", error);
    }
}

// Load summary when dashboard opens
loadDashboardSummary();

// Load monthly spending chart

async function loadMonthlyChart() {
    try {
        // Fetch all expenses using pagination
        let expenses = [];
        let skip = 0;
        const pageSize = 10;

        while (true) {
            const response = await fetch(
                `${API_BASE_URL}/expenses/?skip=${skip}&limit=${pageSize}`,
                {
                    headers: {
                        "Authorization": `Bearer ${token}`
                    }
                }
            );

            if (response.status === 401) {
                localStorage.removeItem("access_token");
                window.location.href = "login.html";
                return;
            }

            if (!response.ok) {
                throw new Error("Unable to load monthly spending data");
            }

            const pageExpenses = await response.json();

            expenses.push(...pageExpenses);

            if (pageExpenses.length < pageSize) {
                break;
            }

            skip += pageSize;
        }

        // Prepare last 6 months
        const labels = [];
        const monthlyTotals = [];
        const today = new Date();

        for (let i = 5; i >= 0; i--) {
            const monthDate = new Date(
                today.getFullYear(),
                today.getMonth() - i,
                1
            );

            const month = monthDate.getMonth();
            const year = monthDate.getFullYear();

            labels.push(
                monthDate.toLocaleString("en-IN", { month: "short" })
            );

            const total = expenses.reduce((sum, expense) => {
                const expenseDate = new Date(
                    expense.date + "T00:00:00"
                );

                if (
                    expenseDate.getMonth() === month &&
                    expenseDate.getFullYear() === year
                ) {
                    return sum + Number(expense.amount);
                }

                return sum;
            }, 0);

            monthlyTotals.push(total);
        }

        // Create line chart
        const ctx = document.getElementById("monthly-chart");

        new Chart(ctx, {
            type: "line",
            data: {
                labels: labels,
                datasets: [{
                    label: "Monthly Spending (₹)",
                    data: monthlyTotals,
                    borderColor: "#2563eb",
                    backgroundColor: "rgba(37, 99, 235, 0.12)",
                    borderWidth: 3,
                    fill: true,
                    tension: 0.3
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });

    } catch (error) {
        console.error("Monthly chart error:", error);
    }
}

loadMonthlyChart();


// Logout functionality
const logoutLink = document.getElementById("logout-link");

logoutLink.addEventListener("click", function (event) {
    event.preventDefault();

    localStorage.removeItem("access_token");

    window.location.href = "login.html";
});