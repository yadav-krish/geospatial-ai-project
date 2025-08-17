"use client";

import { useTheme } from "@/hooks/useTheme";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Sun, Moon, Monitor } from "lucide-react";

export default function ThemeTest() {
  const { theme, currentTheme, setTheme, toggleTheme, isDark } = useTheme();

  return (
    <div className="min-h-screen bg-white dark:bg-neutral-900 text-neutral-900 dark:text-white p-8">
      <Card className="max-w-md mx-auto p-6">
        <h1 className="text-2xl font-bold mb-4">Theme Test</h1>

        <div className="space-y-4">
          <div>
            <p className="text-sm text-neutral-600 dark:text-neutral-400 mb-2">
              Current theme: <strong>{theme}</strong>
            </p>
            <p className="text-sm text-neutral-600 dark:text-neutral-400 mb-2">
              Active theme: <strong>{currentTheme}</strong>
            </p>
            <p className="text-sm text-neutral-600 dark:text-neutral-400 mb-4">
              Is dark: <strong>{isDark ? "Yes" : "No"}</strong>
            </p>
          </div>

          <div className="flex gap-2">
            <Button
              onClick={() => setTheme("light")}
              variant={theme === "light" ? "default" : "outline"}
              size="sm"
            >
              <Sun className="w-4 h-4 mr-2" />
              Light
            </Button>

            <Button
              onClick={() => setTheme("dark")}
              variant={theme === "dark" ? "default" : "outline"}
              size="sm"
            >
              <Moon className="w-4 h-4 mr-2" />
              Dark
            </Button>

            <Button
              onClick={() => setTheme("system")}
              variant={theme === "system" ? "default" : "outline"}
              size="sm"
            >
              <Monitor className="w-4 h-4 mr-2" />
              System
            </Button>
          </div>

          <Button onClick={toggleTheme} className="w-full">
            Toggle Theme
          </Button>
        </div>
      </Card>
    </div>
  );
}
