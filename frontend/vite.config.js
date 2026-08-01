import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// Owner: frontend
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
  },
});
