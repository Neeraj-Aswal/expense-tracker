const API_BASE_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");

// Check login
if (!token) {
    window.location.href = "login.html";
}

// Get expense ID from URL
const params = new URLSearchParams(window.location.search);
const expenseId = params.get("id");

const form = document.getElementById("edit-expense-form");
const message = document.getElementById("edit-message");

// Check whether ID exists
if (!expenseId || !/^\d+$/.test(expenseId)) {
    message.textContent = "Invalid expense ID.";
    form.style.display = "none";
} else {
    loadExpense();
}

// Fetch existing expense
async function loadExpense() {
    try {
        const response = await fetch(
            `${API_BASE_URL}/expenses/${expenseId}`,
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
            throw new Error("Unable to load expense.");
        }

        const expense = await response.json();

        document.getElementById("title").value = expense.title;
        document.getElementById("amount").value = expense.amount;
        document.getElementById("category").value = expense.category;
        document.getElementById("date").value = expense.date || "";
        document.getElementById("payment_method").value =
            expense.payment_method || "";
        document.getElementById("description").value =
            expense.description || "";

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    }
}
// Update expense when form is submitted
form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const expenseData = {
        title: document.getElementById("title").value.trim(),
        amount: Number(document.getElementById("amount").value),
        category: document.getElementById("category").value.trim(),
        description: document.getElementById("description").value.trim() || null,
        date: document.getElementById("date").value || null,
        payment_method: document.getElementById("payment_method").value || null
    };

    try {
        const response = await fetch(
            `${API_BASE_URL}/expenses/${expenseId}`,
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": `Bearer ${token}`
                },
                body: JSON.stringify(expenseData)
            }
        );

        const data = await response.json();

        if (response.status === 401) {
            localStorage.removeItem("access_token");
            window.location.href = "login.html";
            return;
        }

        if (!response.ok) {
            const errorMessage = Array.isArray(data.detail)
                ? data.detail.map(error => error.msg).join(", ")
                : data.detail || "Unable to update expense.";

            throw new Error(errorMessage);
        }

        message.textContent = "Expense updated successfully!";
        message.style.color = "green";

        setTimeout(() => {
            window.location.href = "expenses.html";
        }, 1200);

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    }
});