"use client";

import { motion } from "framer-motion";
import { ArrowRight, Globe } from "lucide-react";
import { Container } from "@/components/ui/Container";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";

export default function HomePage() {
  const features = [
    {
      icon: Globe,
      title: "Feature One",
      description: "Short placeholder description for this feature.",
    },
    {
      icon: Globe,
      title: "Feature Two",
      description: "Short placeholder description for this feature.",
    },
    {
      icon: Globe,
      title: "Feature Three",
      description: "Short placeholder description for this feature.",
    },
  ];

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative pt-24 pb-16 md:pt-32 md:pb-24 bg-gradient-to-br from-blue-50 via-white to-blue-100 dark:from-neutral-900 dark:via-neutral-900 dark:to-neutral-800">
        <Container>
          <div className="text-center max-w-4xl mx-auto">
            <motion.h1
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6 }}
              className="text-4xl md:text-6xl font-bold text-neutral-900 dark:text-white mb-6 leading-tight"
            >
              GeoSpatial&nbsp;
              <span className="bg-gradient-to-r from-blue-500 to-teal-400 bg-clip-text text-transparent">
                Intelligence
              </span>{" "}
              Platform
            </motion.h1>
            <p className="text-lg text-neutral-600 dark:text-neutral-300 mb-8 max-w-2xl mx-auto">
              Analyze, visualize, and understand your geospatial data with AI.
            </p>
            <Button variant="gradient" size="lg" className="group">
              Get Started
              <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
            </Button>
          </div>
        </Container>
      </section>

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
