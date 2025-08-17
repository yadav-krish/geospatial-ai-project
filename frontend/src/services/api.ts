const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
  timestamp: string;
}

export interface LLMResponse {
  response: string;
  analysis?: {
    intent_detected?: boolean;
    confidence?: number;
    timestamp?: string;
    tool_executed?: string;
    river_identified?: string;
    [key: string]: unknown;
  };
  suggestions?: string[];
  data?: unknown;
  geospatial_data?: {
    [key: string]: unknown;
  };
}

export interface GeospatialQuery {
  query: string;
  coordinates?: { lat: number; lng: number };
  file_data?: unknown;
}

export class APIService {
  static async sendChatMessage(
    message: string,
    history?: { role: string; content: string }[]
  ): Promise<LLMResponse> {
    try {
      const response = await fetch(`${API_BASE_URL}/api/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message,
          timestamp: new Date().toISOString(),
          history,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error("API Error:", error);
      throw new Error("Failed to connect to LLM service");
    }
  }

  static async executeGeospatialOperation(
    toolName: string,
    parameters: Record<string, unknown>
  ): Promise<LLMResponse> {
    try {
      const response = await fetch(`${API_BASE_URL}/api/geospatial`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          tool_name: toolName,
          parameters,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error("Geospatial Operation Error:", error);
      throw new Error("Failed to execute geospatial operation");
    }
  }

  static async analyzeGeospatialData(
    analysisType: string,
    parameters: Record<string, unknown>
  ): Promise<LLMResponse> {
    try {
      const response = await fetch(`${API_BASE_URL}/api/analyze`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          analysis_type: analysisType,
          parameters,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error("Geospatial Analysis Error:", error);
      throw new Error("Failed to analyze geospatial data");
    }
  }

  static async uploadFile(file: File): Promise<unknown> {
    try {
      const formData = new FormData();
      formData.append("file", file);

      const response = await fetch(`${API_BASE_URL}/api/upload`, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error("Upload Error:", error);
      throw new Error("Failed to upload file");
    }
  }

  static async checkHealth(): Promise<boolean> {
    try {
      const response = await fetch(`${API_BASE_URL}/health`);
      return response.ok;
    } catch {
      return false;
    }
  }
}
