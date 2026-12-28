const API_BASE_URL = "http://127.0.0.1:8000";
let currentSkip = 0;
const pageSize = 10;
let hasNextPage = false;

const token = localStorage.getItem("access_token");

if (!token) {
    window.location.href = "login.html";
}

async function loadExpenses() {
    const expenseList = document.getElementById("expense-list");

    try {
        // Get filter values
        const category = document.getElementById("category-filter").value.trim();
        const startDate = document.getElementById("start-date").value;
        const endDate = document.getElementById("end-date").value;
        const sortBy = document.getElementById("sort-by").value;
        const sortOrder = document.getElementById("sort-order").value;

        // Build query parameters
        const params = new URLSearchParams();

        if (category) params.append("category", category);
        if (startDate) params.append("start_date", startDate);
        if (endDate) params.append("end_date", endDate);

        params.append("sort_by", sortBy);
        params.append("order", sortOrder);
        params.append("skip", currentSkip);
        params.append("limit", pageSize + 1);

        const response = await fetch(
            `${API_BASE_URL}/expenses/?${params.toString()}`,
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
            throw new Error("Unable to load expenses.");
        }

        const expenses = await response.json();

        hasNextPage = expenses.length > pageSize;
        const displayedExpenses = expenses.slice(0, pageSize);

        // Update pagination controls
        document.getElementById("previous-page").disabled = currentSkip === 0;

        document.getElementById("next-page").disabled = !hasNextPage;

        document.getElementById("page-info").textContent =
            `Page ${Math.floor(currentSkip / pageSize) + 1}`;

        expenseList.innerHTML = "";

        if (expenses.length === 0) {
            expenseList.innerHTML = `
                <tr>
                    <td colspan="6">No expenses found.</td>
                </tr>
            `;
            return;
        }

        displayedExpenses.forEach(expense => {
            const row = document.createElement("tr");

            const values = [
                expense.title,
                expense.category,
                `₹${Number(expense.amount).toFixed(2)}`,
                expense.date || "-",
                expense.payment_method || "-"
            ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        // Actions column
        const actionCell = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "edit-btn";
        editButton.addEventListener("click", function () {
            window.location.href = `edit-expense.html?id=${expense.id}`;
        });

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";
        deleteButton.addEventListener("click", async function () {

        const confirmDelete = confirm(
            `Are you sure you want to delete "${expense.title}"?`
        );

        if (!confirmDelete) {
            return;
        }

        try {
            const response = await fetch(
                `${API_BASE_URL}/expenses/${expense.id}`,
                {
                    method: "DELETE",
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
                throw new Error("Unable to delete expense.");
            }

            alert("Expense deleted successfully!");

            loadExpenses();

        } catch (error) {
            alert(error.message);
            }
        });

        actionCell.append(editButton, deleteButton);
        row.appendChild(actionCell);

        expenseList.appendChild(row);
    });

    } catch (error) {
        console.error(error);

        expenseList.innerHTML = `
            <tr>
                <td colspan="6">Unable to load expenses.</td>
            </tr>
        `;
    }
}

// Apply filters
document.getElementById("apply-filters").addEventListener("click", function () {
    const startDate = document.getElementById("start-date").value;
    const endDate = document.getElementById("end-date").value;

    if (startDate && endDate && startDate > endDate) {
        alert("Start date cannot be later than end date.");
        return;
    }

    currentSkip = 0;
    loadExpenses();
});

// Reset filters
document.getElementById("reset-filters").addEventListener("click", function () {
    document.getElementById("category-filter").value = "";
    document.getElementById("start-date").value = "";
    document.getElementById("end-date").value = "";
    document.getElementById("sort-by").value = "date";
    document.getElementById("sort-order").value = "desc";

    currentSkip = 0;
    loadExpenses();
});

// Previous page
document.getElementById("previous-page").addEventListener("click", function () {
    if (currentSkip >= pageSize) {
        currentSkip -= pageSize;
        loadExpenses();
    }
});

// Next page
document.getElementById("next-page").addEventListener("click", function () {
    if (hasNextPage) {
        currentSkip += pageSize;
        loadExpenses();
    }
});
// Load expenses when page opens
loadExpenses();