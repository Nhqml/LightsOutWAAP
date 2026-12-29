import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";

// Public origin of the deployed site — adjust when deploying elsewhere.
const site = "https://lightsoutwaap.cyberchad.net";

export default defineConfig({
  site,
  integrations: [
    sitemap({
      // Exclude the root locale-detection redirect page (noindex).
      filter: (page) => new URL(page).pathname !== "/",
    }),
  ],
  vite: {
    build: {
      // esbuild's CSS minifier keeps both prefixed and standard declarations.
      // lightningcss (the default) dedupes them and drops one, which would
      // break backdrop-filter on either Safari or Firefox.
      cssMinify: "esbuild",
    },
  },
});
