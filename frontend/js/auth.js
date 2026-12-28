
const API_BASE_URL = "http://127.0.0.1:8000";

const loginForm = document.getElementById("login-form");

loginForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const message = document.getElementById("login-message");

    // Prepare login data
    const formData = new URLSearchParams();

    formData.append("username", username);
    formData.append("password", password);

    try {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: "POST",
            headers: {
                "Content-Type": "application/x-www-form-urlencoded"
            },
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Login failed");
        }

        // Store JWT token
        localStorage.setItem("access_token", data.access_token);

        message.textContent = "Login successful!";
        message.style.color = "green";

        // Redirect to dashboard
        setTimeout(() => {
            window.location.href = "index.html";
        }, 1000);

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    }
});
