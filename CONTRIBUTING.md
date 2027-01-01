# Contributing

All contributions to Teach2Learn are welcome! To contribute, fork this repository, create a new branch, make your changes, and open a pull request when ready!

## Running the development environment

1. In one terminal, run: `docker compose down && docker compose up db; docker compose down`
2. In another terminal, run: `flask run --debug`
3. In your browser, open: `localhost:5000`

## Helpful tips

1. To open the PostgreSQL interactive terminal while the Postgres container is running, enter the following in your terminal: `docker compose exec db psql -U aizen -d ganesha`
2. To convert an SVG to WebP:
    1. `rsvg-convert input.svg -o temp.png`
    2. `cwebp -q <quality> temp.png -o output.webp`
        1. You may optionally use `-lossless` in place of `-q <quality>`
