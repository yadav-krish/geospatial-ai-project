"use client";

import React, { useState } from "react";
import { Hero } from "@/components/ui/Hero";
import { Input } from "@/components/ui/Input";
import { Select } from "@/components/ui/Select";
import {
  Spinner,
  SkeletonCard,
  SkeletonText,
  LoadingButton,
  LoadingOverlay,
} from "@/components/ui/Loading";
import { useToast } from "@/components/ui/Toast";
import { Badge } from "@/components/ui/Badge";
import { Upload, Bell, MapPin } from "lucide-react";

export default function DemoPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [searchQuery, setSearchQuery] = useState("");
  const [selectedOption, setSelectedOption] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const { success, error, warning, info } = useToast();

  const selectOptions = [
    { value: "satellite", label: "Satellite Imagery" },
    { value: "terrain", label: "Terrain Analysis" },
    { value: "weather", label: "Weather Data" },
    { value: "urban", label: "Urban Planning" },
  ];

  const handleSearch = (query: string) => {
    setSearchQuery(query);
    info("Search initiated", `Searching for: ${query}`);
  };

  const handleFileUpload = () => {
    setIsLoading(true);
    setTimeout(() => {
      setIsLoading(false);
      success("Upload complete", "File uploaded successfully!");
    }, 2000);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-earth-50 to-earth-100 dark:from-earth-900 dark:to-earth-800">
      {/* Hero Section */}
      <Hero
        title="UI Components Demo"
        subtitle="Explore our comprehensive collection"
        description="Discover our beautifully crafted geospatial UI components with dark mode support, animations, and accessibility features built-in."
        backgroundVariant="gradient"
        showSearch={true}
        onSearch={handleSearch}
        primaryAction={{
          text: "Get Started",
          onClick: () =>
            success(
              "Welcome!",
              "Let's start building amazing geospatial applications!"
            ),
        }}
        secondaryAction={{
          text: "Learn More",
          onClick: () =>
            info(
              "Documentation",
              "Check out our comprehensive component documentation."
            ),
        }}
      />

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12 space-y-16">
        {/* Badges Section */}
        <section>
          <h2 className="text-3xl font-bold text-earth-800 dark:text-earth-100 mb-8">
            Status Badges
          </h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="space-y-3">
              <h3 className="text-sm font-medium text-earth-600 dark:text-earth-300">
                Status Types
              </h3>
              <div className="flex flex-wrap gap-2">
                <Badge variant="success">Online</Badge>
                <Badge variant="warning">Processing</Badge>
                <Badge variant="error">Offline</Badge>
                <Badge variant="secondary">Pending</Badge>
              </div>
            </div>
            <div className="space-y-3">
              <h3 className="text-sm font-medium text-earth-600 dark:text-earth-300">
                Sizes
              </h3>
              <div className="flex flex-wrap gap-2">
                <Badge size="sm">Small</Badge>
                <Badge size="md">Medium</Badge>
                <Badge size="lg">Large</Badge>
              </div>
            </div>
            <div className="space-y-3">
              <h3 className="text-sm font-medium text-earth-600 dark:text-earth-300">
                With Icons
              </h3>
              <div className="flex flex-wrap gap-2">
                <Badge variant="success" icon={<MapPin className="w-3 h-3" />}>
                  Located
                </Badge>
                <Badge variant="secondary" icon={<Bell className="w-3 h-3" />}>
                  Alert
                </Badge>
              </div>
            </div>
            <div className="space-y-3">
              <h3 className="text-sm font-medium text-earth-600 dark:text-earth-300">
                Special
              </h3>
              <div className="flex flex-wrap gap-2">
                <Badge variant="gradient">Premium</Badge>
                <Badge variant="outline">Draft</Badge>
              </div>
            </div>
          </div>
        </section>

        {/* Input Components */}
        <section>
          <h2 className="text-3xl font-bold text-earth-800 dark:text-earth-100 mb-8">
            Input Components
          </h2>
          <div className="grid md:grid-cols-2 gap-8">
            <div className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-earth-700 dark:text-earth-300 mb-2">
                  Email Input
                </label>
                <Input
                  type="email"
                  placeholder="Enter your email"
                  value={email}
                  onChange={(e: React.ChangeEvent<HTMLInputElement>) =>
                    setEmail(e.target.value)
                  }
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-earth-700 dark:text-earth-300 mb-2">
                  Password Input
                </label>
                <Input
                  type="password"
                  placeholder="Enter your password"
                  value={password}
                  onChange={(e: React.ChangeEvent<HTMLInputElement>) =>
                    setPassword(e.target.value)
                  }
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-earth-700 dark:text-earth-300 mb-2">
                  Search Input
                </label>
                <Input
                  type="search"
                  placeholder="Search geospatial data..."
                  value={searchQuery}
                  onChange={(e: React.ChangeEvent<HTMLInputElement>) =>
                    setSearchQuery(e.target.value)
                  }
                />
              </div>
            </div>

            <div className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-earth-700 dark:text-earth-300 mb-2">
                  Input with Icon
                </label>
                <Input
                  placeholder="Upload file..."
                  icon={<Upload className="w-4 h-4" />}
                  readOnly
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-earth-700 dark:text-earth-300 mb-2">
                  Error State
                </label>
                <Input
                  placeholder="Invalid input"
                  error="This field is required"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-earth-700 dark:text-earth-300 mb-2">
                  Disabled State
                </label>
                <Input
                  placeholder="Disabled input"
                  disabled
                  value="Read-only data"
                />
              </div>
            </div>
          </div>
        </section>

        {/* Select Component */}
        <section>
          <h2 className="text-3xl font-bold text-earth-800 dark:text-earth-100 mb-8">
            Select Dropdown
          </h2>
          <div className="grid md:grid-cols-2 gap-8">
            <div>
              <label className="block text-sm font-medium text-earth-700 dark:text-earth-300 mb-2">
                Analysis Type
              </label>
              <Select
                options={selectOptions}
                value={selectedOption}
                onValueChange={setSelectedOption}
                placeholder="Choose analysis type..."
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-earth-700 dark:text-earth-300 mb-2">
                Disabled Select
              </label>
              <Select
                options={selectOptions}
                value=""
                onValueChange={() => {}}
                placeholder="Disabled select..."
                disabled
              />
            </div>
          </div>
        </section>

        {/* Loading States */}
        <section>
          <h2 className="text-3xl font-bold text-earth-800 dark:text-earth-100 mb-8">
            Loading States
          </h2>
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
            <div className="space-y-4">
              <h3 className="text-lg font-semibold text-earth-700 dark:text-earth-300">
                Spinners
              </h3>
              <div className="p-6 bg-white dark:bg-earth-800 rounded-lg border border-earth-200 dark:border-earth-700">
                <Spinner size="sm" className="mb-4" />
                <Spinner size="md" className="mb-4" />
                <Spinner size="lg" />
              </div>
            </div>

            <div className="space-y-4">
              <h3 className="text-lg font-semibold text-earth-700 dark:text-earth-300">
                Skeleton Cards
              </h3>
              <SkeletonCard />
            </div>

            <div className="space-y-4">
              <h3 className="text-lg font-semibold text-earth-700 dark:text-earth-300">
                Skeleton Text
              </h3>
              <SkeletonText />
            </div>
          </div>

          <div className="mt-8">
            <h3 className="text-lg font-semibold text-earth-700 dark:text-earth-300 mb-4">
              Interactive Demo
            </h3>
            <LoadingButton
              loading={isLoading}
              onClick={handleFileUpload}
              className="inline-flex items-center px-6 py-3 bg-earth-600 text-white rounded-lg hover:bg-earth-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            >
              <Upload className="w-4 h-4 mr-2" />
              Upload File
            </LoadingButton>
          </div>
        </section>

        {/* Toast Notifications */}
        <section>
          <h2 className="text-3xl font-bold text-earth-800 dark:text-earth-100 mb-8">
            Toast Notifications
          </h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <button
              onClick={() =>
                success("Success!", "Data processed successfully.")
              }
              className="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors"
            >
              Success Toast
            </button>
            <button
              onClick={() => warning("Warning!", "Check your input data.")}
              className="px-4 py-2 bg-amber-600 text-white rounded-lg hover:bg-amber-700 transition-colors"
            >
              Warning Toast
            </button>
            <button
              onClick={() => error("Error!", "Failed to connect to server.")}
              className="px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition-colors"
            >
              Error Toast
            </button>
            <button
              onClick={() => info("Info!", "New features available!")}
              className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
            >
              Info Toast
            </button>
          </div>
        </section>

        {/* Loading Overlay Demo */}
        <section>
          <h2 className="text-3xl font-bold text-earth-800 dark:text-earth-100 mb-8">
            Loading Overlay
          </h2>
          <LoadingOverlay loading={isLoading} message="Processing your file...">
            <div className="p-8 bg-white dark:bg-earth-800 rounded-lg border border-earth-200 dark:border-earth-700">
              <h3 className="text-lg font-semibold mb-4">Content Area</h3>
              <p className="text-earth-600 dark:text-earth-300">
                This content will be covered with a loading overlay when the
                upload button is clicked. The overlay provides visual feedback
                while operations are in progress.
              </p>
            </div>
          </LoadingOverlay>
        </section>
      </div>
    </div>
  );
}
