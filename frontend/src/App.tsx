import React from "react";
import { MainLayout } from "./components/layout/MainLayout";
import ChatInterface from "./components/chat/ChatInterface";

function App() {
  return (
    <MainLayout>
      <div className="container mx-auto px-4 py-8">
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">
            GeoSpatial LLM Platform
          </h1>
          <p className="text-lg text-gray-600 dark:text-gray-300">
            Chat with AI about geospatial data and analysis
          </p>
        </div>

        {/* This is where the chat interface should appear */}
        <ChatInterface />
      </div>
    </MainLayout>
  );
}

export default App;
