import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Optimize performance
  experimental: {
    optimizePackageImports: ["framer-motion", "lucide-react"],
  },
  // Reduce bundle size
  compiler: {
    removeConsole: process.env.NODE_ENV === "production",
  },
};

export default nextConfig;
