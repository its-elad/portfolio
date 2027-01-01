import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";
import { site } from "./src/content/site.ts";

export default defineConfig({
  base: "./",
  plugins: [
    react(),
    tailwindcss(),
    {
      name: "site-details",
      transformIndexHtml: () => [
        { tag: "title", children: site.title },
        {
          tag: "meta",
          attrs: { name: "description", content: site.description },
        },
      ],
    },
  ],
  preview: { port: 8080 },
  server: { port: 8080 },
});
