document.getElementById("askBtn").addEventListener("click", async () => {
  const question = document.getElementById("question").value.trim();
  const answerBox = document.getElementById("answer-box");

  if (!question) {
    answerBox.innerHTML = "<p>Please enter a question.</p>";
    return;
  }

  answerBox.innerHTML = "<p><b>Loading...</b></p>";

  try {
    const res = await fetch("http://127.0.0.1:8000/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ q: question }),
    });

    const data = await res.json();
    answerBox.innerHTML = `<pre>${data.answer}</pre>`;
  } catch (err) {
    answerBox.innerHTML = `<p style="color:red;">Error connecting to backend.</p>`;
  }
});
