async function sendMessage() {
  const message = document.getElementById("userInput").value.trim();
  
  if (!message) {
    alert("Please enter a message");
    return;
  }

  // Show loading states
  document.getElementById("gptRes").innerText = "Loading...";
  document.getElementById("geminiRes").innerText = "Loading...";
  document.getElementById("deepseekRes").innerText = "Loading...";
  document.getElementById("gptRes").className = "loading";
  document.getElementById("geminiRes").className = "loading";
  document.getElementById("deepseekRes").className = "loading";

  try {
    const response = await fetch("http://localhost:3000/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message })
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();

    // Update responses and remove loading class
    document.getElementById("gptRes").innerText = data.chatgpt || "No response";
    document.getElementById("geminiRes").innerText = data.gemini || "No response";
    document.getElementById("deepseekRes").innerText = data.deepseek || "No response";
    
    document.getElementById("gptRes").className = "";
    document.getElementById("geminiRes").className = "";
    document.getElementById("deepseekRes").className = "";

    // Clear the input
    document.getElementById("userInput").value = "";

  } catch (error) {
    console.error("Error:", error);
    document.getElementById("gptRes").innerText = "Error: " + error.message;
    document.getElementById("geminiRes").innerText = "Error: " + error.message;
    document.getElementById("deepseekRes").innerText = "Error: " + error.message;
    
    document.getElementById("gptRes").className = "";
    document.getElementById("geminiRes").className = "";
    document.getElementById("deepseekRes").className = "";
  }
}

// Allow sending message with Enter key
document.getElementById("userInput").addEventListener("keydown", function(event) {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    sendMessage();
  }
});
