const API_BASE_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");

// Redirect to login if user is not logged in
if (!token) {
    window.location.href = "login.html";
}

const expenseForm = document.getElementById("expense-form");
const message = document.getElementById("expense-message");

expenseForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const expenseData = {
        title: document.getElementById("title").value.trim(),
        amount: Number(document.getElementById("amount").value),
        category: document.getElementById("category").value.trim()
    };

    const description = document.getElementById("description").value.trim();
    const date = document.getElementById("date").value;
    const paymentMethod = document.getElementById("payment_method").value;

    // Add optional fields only when they have values
    if (description) {
        expenseData.description = description;
    }

    if (date) {
        expenseData.date = date;
    }

    if (paymentMethod) {
        expenseData.payment_method = paymentMethod;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/expenses/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(expenseData)
        });

        const data = await response.json();

        if (response.status === 401) {
            localStorage.removeItem("access_token");
            window.location.href = "login.html";
            return;
        }

        if (!response.ok) {
            const errorMessage = Array.isArray(data.detail)
                ? data.detail.map(error => error.msg).join(", ")
                : data.detail || "Unable to add expense.";

            throw new Error(errorMessage);
        }

        message.textContent = "Expense added successfully!";
        message.style.color = "green";

        expenseForm.reset();

        setTimeout(() => {
            window.location.href = "index.html";
        }, 1200);

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    }
});