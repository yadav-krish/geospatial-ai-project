"use client";

import ChatInterface from "../components/chat/ChatInterface";

export default function Home() {
  return (
    <main className="min-h-screen p-8 bg-white">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold text-center mb-4">GeoSpatial LLM</h1>
        <p className="text-center mb-6 text-gray-600">
          Chat with AI about geospatial data analysis.
        </p>

        {/* Chat Interface - Main Feature */}
        <div className="max-w-3xl mx-auto">
          <ChatInterface />
        </div>

        {/* Simple Footer */}
        <div className="text-center mt-12">
          <p className="text-gray-500 text-sm">
            Ask questions about spatial analysis, mapping, or data visualization
          </p>
        </div>
      </div>
    </main>
  );
}
