# Multi AI Chat Application

A web application that allows you to chat with multiple AI models simultaneously: ChatGPT, Gemini, and DeepSeek.

## Features

- Chat with three AI models at once
- Beautiful, responsive UI
- Real-time loading states
- Error handling for each AI service
- Support for environment variables for API keys

## Setup

1. Install dependencies:
   ```bash
   npm install
   ```

2. Configure API keys:
   
   **Option 1: Environment Variables (Recommended)**
   ```bash
   # Windows
   set OPENAI_KEY=your_openai_api_key
   set GEMINI_KEY=your_gemini_api_key
   set DEEPSEEK_KEY=your_deepseek_api_key
   
   # Linux/Mac
   export OPENAI_KEY=your_openai_api_key
   export GEMINI_KEY=your_gemini_api_key
   export DEEPSEEK_KEY=your_deepseek_api_key
   ```
   
   **Option 2: Edit the node.js file**
   Replace the placeholder API keys in `node.js` with your actual keys.

3. Start the server:
   ```bash
   npm start
   ```

4. Open your browser and go to `http://localhost:3000`

## API Keys

You'll need API keys from:
- [OpenAI](https://platform.openai.com/api-keys) for ChatGPT
- [Google AI Studio](https://makersuite.google.com/app/apikey) for Gemini
- [DeepSeek](https://platform.deepseek.com/) for DeepSeek

## Usage

1. Type your message in the text area
2. Click "Send" or press Enter
3. View responses from all three AI models
4. Each AI response will show loading states and error messages if something goes wrong

## Troubleshooting

- If you see "API key not configured", make sure you've set up your API keys correctly
- If you see connection errors, ensure the server is running on port 3000
- Check the browser console for detailed error messages
