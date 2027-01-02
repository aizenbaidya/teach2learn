import { defineConfig } from "vite";

export default defineConfig({
    base: "/static/dist",
    build: {
        outDir: "static/dist",
        rolldownOptions: {
            input: {
                404: "static/js/404.js",
                base: "static/js/base.js",
                home: "static/js/home.js",
                "auth-base": "static/js/auth/auth-base.js",
                signup: "static/js/auth/signup.js",
            },
            output: {
                entryFileNames: "[name].js",
                assetFileNames: "[name][extname]",
            },
        },
    },
});
