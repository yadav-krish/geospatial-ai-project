import React from "react";

interface MainLayoutProps {
  children: React.ReactNode;
}

export function MainLayout({ children }: MainLayoutProps) {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 dark:from-gray-900 dark:to-gray-800">
      <nav className="border-b bg-white/80 backdrop-blur-sm dark:bg-gray-900/80">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16 items-center">
            <div className="flex items-center space-x-4">
              <h1 className="text-xl font-bold">
                <span className="text-gray-900 dark:text-white">
                  GeoSpatial
                </span>{" "}
                <span className="text-blue-600 dark:text-blue-400 font-extrabold">
                  LLM
                </span>{" "}
                <span className="text-indigo-600 dark:text-indigo-400 font-extrabold">
                  Intelligence
                </span>
              </h1>
            </div>
            <div className="flex items-center space-x-4">
              <span className="px-4 py-2 text-sm font-medium text-blue-600 dark:text-blue-400">
                🤖 AI Chat Ready
              </span>
            </div>
          </div>
        </div>
      </nav>
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {children}
      </main>
    </div>
  );
}
