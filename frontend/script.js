document.getElementById("todoForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const task = document.getElementById("task").value;

  try {
    const response = await fetch("http://localhost:5000/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ task }),
    });

    const data = await response.json();
    alert("Task added: " + data.task);

    const tasksResp = await fetch("http://localhost:5000/tasks");
    const tasks = await tasksResp.json();
    console.log("All tasks:", tasks);

  } catch (error) {
    alert("Error: " + error.message);
  }
});
