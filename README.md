# Half Decent Man

Men's lifestyle blog (style, grooming, hobbies, hosting) at https://halfdecentman.com. Hosted on Cloudflare Pages, which rebuilds the site every time this repo changes.

## How it builds

- Cloudflare runs `python3 build.py` and publishes the `dist` folder.
- `posts.py` holds the posts. `build.py` holds the page layouts and the Grinch gift guide.
- `static/` is copied into the site as is: `assets.css` and `images/`.
- `links.json` holds your SiteStripe links. Anything in it replaces the Amazon search link on that product's button.

## Photos

Save blog photos into `static/images/` with the exact file names from the weekly photo prompts file (for example `game-night-setup-1.jpg`). Until a photo is there, the site shows a dark block in its place.

## Link swap

The Half Decent Man Link Swap page saves your SiteStripe links and starts the swap task, which writes them into `links.json` and pushes. The site is live with your links a few minutes later.

`links.json` looks like this (post slug, then product id):

```json
{
  "game-night-setup": { "item-1": "https://amzn.to/xxxx", "item-2": "https://amzn.to/yyyy" },
  "grinch-nfl-gift-guide": { "collection": "https://www.amazon.com/shop/yourstorefront/list/xxxx" }
}
```

Product ids: `item-1`, `item-2` and so on in the order they appear in the post, `extra` for the extra button at the end of a post, and `collection` for the Grinch guide's two "Shop the full collection" buttons.
