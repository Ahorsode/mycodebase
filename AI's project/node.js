import express from "express";
import fetch from "node-fetch";
import cors from "cors";

const app = express();
app.use(cors());
app.use(express.json());
app.use(express.static('.'));

// API keys - replace with your actual keys or use environment variables
const OPENAI_KEY = process.env.OPENAI_KEY || "your_openai_api_key";
const GEMINI_KEY = process.env.GEMINI_KEY || "your_gemini_api_key";
const DEEPSEEK_KEY = process.env.DEEPSEEK_KEY || "your_deepseek_api_key";

// Chat endpoint
app.post("/chat", async (req, res) => {
  const { message } = req.body;

  if (!message) {
    return res.status(400).json({ error: "Message is required" });
  }

  try {
    const responses = {};

    // Send to ChatGPT
    if (OPENAI_KEY !== "your_openai_api_key") {
      try {
        const gptRes = await fetch("https://api.openai.com/v1/chat/completions", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${OPENAI_KEY}`
          },
          body: JSON.stringify({
            model: "gpt-3.5-turbo",
            messages: [{ role: "user", content: message }]
          })
        });
        const gptData = await gptRes.json();
        responses.chatgpt = gptData.choices?.[0]?.message?.content || "No response from ChatGPT";
      } catch (error) {
        responses.chatgpt = "Error: " + error.message;
      }
    } else {
      responses.chatgpt = "API key not configured";
    }

    // Send to Gemini
    if (GEMINI_KEY !== "your_gemini_api_key") {
      try {
        const geminiRes f= await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key=${GEMINI_KEY}`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            contents: [{ parts: [{ text: message }] }]
          })
        });
        const geminiData = await geminiRes.json();
        responses.gemini = geminiData.candidates?.[0]?.content?.parts?.[0]?.text || "No response from Gemini";
      } catch (error) {
        responses.gemini = "Error: " + error.message;
      }
    } else {
      responses.gemini = "API key not configured";
    }

    // Send to DeepSeek
    if (DEEPSEEK_KEY !== "your_deepseek_api_key") {
      try {
        const deepseekRes = await fetch("https://api.deepseek.com/v1/chat/completions", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${DEEPSEEK_KEY}`
          },
          body: JSON.stringify({
            model: "deepseek-chat",
            messages: [{ role: "user", content: message }]
          })
        });
        const deepseekData = await deepseekRes.json();
        responses.deepseek = deepseekData.choices?.[0]?.message?.content || "No response from DeepSeek";
      } catch (error) {
        responses.deepseek = "Error: " + error.message;
      }
    } else {
      responses.deepseek = "API key not configured";
    }

    res.json(responses);

  } catch (err) {
    console.error("Server error:", err);
    res.status(500).json({ error: "Failed to fetch responses" });
  }
});

app.listen(3000, () => console.log("Server running at http://localhost:3000"));
