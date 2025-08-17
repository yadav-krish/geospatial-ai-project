# Gemini API Integration Setup

The GeoSpatial LLM Orchestrator now uses Google Gemini API to provide intelligent, context-aware responses for geospatial analysis queries.

## Setup Instructions

### 1. Get Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key

### 2. Set Environment Variable

#### On Windows (PowerShell):

```powershell
$env:GEMINI_API_KEY="your-api-key-here"
```

#### On Windows (Command Prompt):

```cmd
set GEMINI_API_KEY=your-api-key-here
```

#### On Linux/macOS:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

### 3. Persistent Setup (Recommended)

Create a `.env` file in the backend directory:

```env
GEMINI_API_KEY=your-api-key-here
OPENAI_API_KEY=your-openai-key-if-you-have-one
```

### 4. Test the Integration

After setting up the API key, restart the backend server and try a query like:

- "Check water toxicity of Krishna River"
- "Analyze flood risk for Ganges"
- "Get satellite data for agricultural monitoring"

## Features Enabled by Gemini Integration

✅ **Intelligent Analysis**: Gemini provides expert-level interpretation of geospatial data
✅ **Contextual Responses**: Responses are tailored to your specific query
✅ **Health Impact Assessment**: Detailed health implications for water quality analysis
✅ **Actionable Recommendations**: Practical next steps based on analysis results
✅ **Technical Explanations**: Complex geospatial concepts explained clearly
✅ **Fallback Support**: System gracefully falls back if Gemini is unavailable

## API Usage

The system automatically:

1. Detects geospatial queries
2. Executes appropriate analysis tools
3. Sends data and context to Gemini
4. Returns intelligent, comprehensive responses

No code changes needed - just set the API key and enjoy enhanced responses!
