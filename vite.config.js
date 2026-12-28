import { defineConfig } from "vite";

export default defineConfig({
    base: "/static/dist",
    build: {
        outDir: "static/dist",
        rolldownOptions: {
            input: {
                base: "static/js/base.js",
                "auth-base": "static/css/auth-base.css",
            },
            output: {
                entryFileNames: "[name].js",
                assetFileNames: "[name][extname]",
            },
        },
    },
});
