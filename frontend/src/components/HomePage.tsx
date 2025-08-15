"use client";

import { motion } from "framer-motion";
import { ArrowRight, Globe, MapPin, Satellite, BarChart3 } from "lucide-react";
import { Container } from "@/components/ui/Container";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Hero } from "@/components/ui/Hero";
import { useToast } from "@/components/ui/Toast";

export default function HomePage() {
  const { success, info } = useToast();

  const features = [
    {
      icon: Satellite,
      title: "Satellite Data Analysis",
      description:
        "Process and analyze satellite imagery with advanced AI algorithms for insights.",
    },
    {
      icon: MapPin,
      title: "Location Intelligence",
      description:
        "Extract meaningful patterns from geographical data with machine learning.",
    },
    {
      icon: BarChart3,
      title: "Spatial Analytics",
      description:
        "Generate comprehensive reports and visualizations from your spatial data.",
    },
  ];

  const handleGetStarted = () => {
    success("Welcome!", "Let's start analyzing your geospatial data!");
  };

  const handleLearnMore = () => {
    info(
      "Learn More",
      "Explore our comprehensive documentation and tutorials."
    );
  };

  const handleSearch = (query: string) => {
    info("Search", `Searching for: ${query}`);
  };

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <Hero
        title="GeoSpatial Intelligence Platform"
        titleElement={
          <>
            GeoSpatial&nbsp;
            <span className="bg-gradient-to-r from-blue-500 to-teal-400 bg-clip-text text-transparent">
              Intelligence
            </span>{" "}
            Platform
          </>
        }
        description="Analyze, visualize, and understand your geospatial data with AI-powered tools. Process satellite imagery, extract location intelligence, and generate comprehensive spatial analytics."
        backgroundVariant="gradient"
        showSearch={true}
        onSearch={handleSearch}
        primaryAction={{
          text: "Get Started",
          onClick: handleGetStarted,
        }}
        secondaryAction={{
          text: "Learn More",
          onClick: handleLearnMore,
        }}
      />

      {/* Features Section */}
      <section className="py-16 md:py-24 bg-white dark:bg-neutral-900">
        <Container>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {features.map((feature) => (
              <Card
                key={feature.title}
                className="h-full hover:shadow-lg transition-all duration-300"
              >
                <div className="p-6 text-center">
                  <div className="w-12 h-12 bg-gradient-to-r from-blue-500 to-teal-400 rounded-xl flex items-center justify-center mb-4">
                    <feature.icon className="w-6 h-6 text-white" />
                  </div>
                  <h3 className="text-lg font-semibold text-neutral-900 dark:text-white mb-2">
                    {feature.title}
                  </h3>
                  <p className="text-neutral-600 dark:text-neutral-400">
                    {feature.description}
                  </p>
                </div>
              </Card>
            ))}
          </div>
        </Container>
      </section>

      {/* Footer */}
      <footer className="py-6 bg-neutral-100 dark:bg-neutral-800 text-center text-sm text-neutral-500 dark:text-neutral-400">
        © {new Date().getFullYear()} GeoSpatial Platform. All rights reserved.
      </footer>
    </div>
  );
}
