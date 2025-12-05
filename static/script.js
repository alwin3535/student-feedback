document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("feedbackForm");

  if (!form) return;

  form.addEventListener("submit", function (e) {
    e.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const message = document.getElementById("message").value.trim();

    if (name === "" || email === "" || message === "") {
      alert("All fields are required!");
      return;
    }

    const formData = new URLSearchParams();
    formData.append("name", name);
    formData.append("email", email);
    formData.append("message", message);

    fetch("/submit", {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded"
      },
      body: formData.toString()
    })
    .then(response => response.text())
    .then(data => {
      alert("Feedback submitted successfully!");
      form.reset();
    })
    .catch(error => {
      console.error("Error:", error);
      alert("Server error!");
    });
  });
});
