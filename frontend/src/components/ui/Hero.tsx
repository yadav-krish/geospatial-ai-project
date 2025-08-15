import React from "react";
import { motion } from "framer-motion";
import { ArrowRight, Play } from "lucide-react";
import { Container } from "@/components/ui/Container";
import { Button } from "@/components/ui/Button";
import { SearchInput } from "@/components/ui/Input";

export interface HeroProps {
  title: string;
  subtitle?: string;
  description: string;
  primaryAction?: {
    text: string;
    onClick: () => void;
  };
  secondaryAction?: {
    text: string;
    onClick: () => void;
  };
  showSearch?: boolean;
  onSearch?: (query: string) => void;
  backgroundVariant?: "gradient" | "simple" | "dots";
  titleElement?: React.ReactNode; // Allow custom title with styling
}

export function Hero({
  title,
  subtitle,
  description,
  primaryAction,
  secondaryAction,
  showSearch = false,
  onSearch,
  backgroundVariant = "gradient",
  titleElement,
}: HeroProps) {
  const backgroundClasses = {
    gradient:
      "bg-gradient-to-br from-primary-50 via-white to-secondary-50 dark:from-neutral-900 dark:via-neutral-900 dark:to-neutral-800",
    simple: "bg-white dark:bg-neutral-900",
    dots: "bg-white dark:bg-neutral-900 bg-[radial-gradient(circle_at_1px_1px,_rgb(0_0_0_/_15%)_1px,_transparent_0)] [background-size:20px_20px] dark:bg-[radial-gradient(circle_at_1px_1px,_rgb(255_255_255_/_15%)_1px,_transparent_0)]",
  };

  return (
    <section
      className={`relative pt-24 pb-16 md:pt-32 md:pb-24 overflow-hidden ${backgroundClasses[backgroundVariant]}`}
    >
      {/* Background Animation */}
      {backgroundVariant === "gradient" && (
        <div className="absolute inset-0 overflow-hidden">
          <motion.div
            animate={{
              scale: [1, 1.1, 1],
              rotate: [0, 5, 0],
            }}
            transition={{
              duration: 20,
              repeat: Infinity,
              ease: "linear",
            }}
            className="absolute -top-1/2 -right-1/2 w-full h-full bg-gradient-to-br from-primary-100/30 to-secondary-100/30 rounded-full blur-3xl"
          />
          <motion.div
            animate={{
              scale: [1.1, 1, 1.1],
              rotate: [5, 0, 5],
            }}
            transition={{
              duration: 15,
              repeat: Infinity,
              ease: "linear",
            }}
            className="absolute -bottom-1/2 -left-1/2 w-full h-full bg-gradient-to-tr from-secondary-100/30 to-accent-100/30 rounded-full blur-3xl"
          />
        </div>
      )}

      <Container className="relative z-10">
        <div className="text-center max-w-4xl mx-auto">
          {/* Subtitle */}
          {subtitle && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5 }}
              className="mb-6"
            >
              <span className="inline-block px-4 py-2 bg-primary-100 dark:bg-primary-900/30 text-primary-600 dark:text-primary-400 rounded-full text-sm font-medium">
                {subtitle}
              </span>
            </motion.div>
          )}

          {/* Main Title */}
          <motion.h1
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.1 }}
            className="text-4xl md:text-6xl lg:text-7xl font-bold text-neutral-900 dark:text-white mb-6 leading-tight"
          >
            {titleElement ||
              title.split(" ").map((word, index) => {
                // Highlight specific words with gradient
                if (
                  word.toLowerCase().includes("geospatial") ||
                  word.toLowerCase().includes("spatial") ||
                  word.toLowerCase().includes("geo")
                ) {
                  return (
                    <span
                      key={index}
                      className="bg-gradient-geo bg-clip-text text-transparent"
                    >
                      {word}{" "}
                    </span>
                  );
                }
                return word + " ";
              })}
          </motion.h1>

          {/* Description */}
          <motion.p
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
            className="text-lg md:text-xl text-neutral-600 dark:text-neutral-300 mb-8 max-w-3xl mx-auto leading-relaxed"
          >
            {description}
          </motion.p>

          {/* Search Input */}
          {showSearch && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: 0.3 }}
              className="mb-8 max-w-md mx-auto"
            >
              <SearchInput
                placeholder="Search datasets, tools, or analysis..."
                onSearch={onSearch}
                className="h-14 text-base"
              />
            </motion.div>
          )}

          {/* Action Buttons */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: showSearch ? 0.4 : 0.3 }}
            className="flex flex-col sm:flex-row gap-4 justify-center items-center"
          >
            {primaryAction && (
              <Button
                variant="gradient"
                size="lg"
                onClick={primaryAction.onClick}
                className="group min-w-[200px]"
              >
                {primaryAction.text}
                <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
              </Button>
            )}

            {secondaryAction && (
              <Button
                variant="secondary"
                size="lg"
                onClick={secondaryAction.onClick}
                className="group min-w-[200px] bg-white/10 border border-white/20 text-neutral-900 dark:text-white hover:bg-white/20 dark:hover:bg-white/10 backdrop-blur-sm"
              >
                <Play className="w-5 h-5 mr-2" />
                {secondaryAction.text}
              </Button>
            )}
          </motion.div>
        </div>
      </Container>
    </section>
  );
}
