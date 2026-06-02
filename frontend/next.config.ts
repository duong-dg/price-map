import path from "path";
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  allowedDevOrigins: ["172.16.149.227"],
  turbopack: {
    root: path.resolve(__dirname),
  },
};

export default nextConfig;
