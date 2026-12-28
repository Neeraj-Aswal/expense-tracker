const API_BASE_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");

if (!token) {
    window.location.href = "login.html";
}

async function loadSummary() {
    const categoryList = document.getElementById("category-list");

    try {
        const response = await fetch(
            `${API_BASE_URL}/expenses/summary`,
            {
                method: "GET",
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
            throw new Error("Unable to load spending summary.");
        }

        const summary = await response.json();

        // Display total spending
        document.getElementById("total-amount").textContent =
            `₹${Number(summary.total_amount).toFixed(2)}`;

        // Display transaction count
        document.getElementById("total-transactions").textContent =
            summary.total_expenses;

        // Display average expense
        document.getElementById("average-expense").textContent =
            `₹${Number(summary.average_expense).toFixed(2)}`;

        // Display category-wise spending
        categoryList.innerHTML = "";

        const categories = Object.entries(summary.category_wise_spending);

        if (categories.length === 0) {
            categoryList.textContent = "No expenses recorded yet.";
            return;
        }

        categories.forEach(([category, amount]) => {
            const item = document.createElement("div");
            item.className = "category-item";

            const categoryName = document.createElement("span");
            categoryName.textContent = category;

            const categoryAmount = document.createElement("strong");
            categoryAmount.textContent =
                `₹${Number(amount).toFixed(2)}`;

            item.append(categoryName, categoryAmount);
            categoryList.appendChild(item);
        });

        
        // Create improved spending doughnut chart
        const ctx = document.getElementById("spending-chart");

        const chartColors = [
            "#2563eb",
            "#16a34a",
            "#f59e0b",
            "#dc2626",
            "#9333ea",
            "#0891b2",
            "#ea580c",
            "#db2777",
            "#64748b"
        ];

        new Chart(ctx, {
            type: "doughnut",

            data: {
                labels: categories.map(([category]) => category),

                datasets: [{
                    label: "Spending by Category",

                    data: categories.map(([, amount]) => Number(amount)),

                    backgroundColor: chartColors,

                    borderColor: "#ffffff",
                    borderWidth: 4,
                    hoverOffset: 12,
                    borderRadius: 5,
                    spacing: 3
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                cutout: "68%",

                animation: {
                    animateRotate: true,
                    duration: 1200
                },

                plugins: {
                    legend: {
                        position: "bottom",

                        labels: {
                            usePointStyle: true,
                            pointStyle: "circle",
                            padding: 20,
                            color: "#334155",
                            font: {
                                size: 13,
                                family: "Arial"
                            }
                        }
                    },

                    tooltip: {
                        backgroundColor: "#0f172a",
                        padding: 12,
                        cornerRadius: 8,

                        callbacks: {
                            label: function (context) {
                                const amount = context.parsed;
                                const total = context.dataset.data.reduce(
                                    (sum, value) => sum + value, 0
                                );
                            
                                const percentage = total > 0
                                    ? ((amount / total) * 100).toFixed(1)
                                    : "0.0";
                            
                                return ` ₹${amount.toFixed(2)} (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });

    } catch (error) {
        console.error("Summary error:", error);
        categoryList.textContent = error.message;
    }
}

loadSummary();
