# Half Decent Man

Men's lifestyle blog (style, grooming, hobbies, hosting) at https://halfdecentman.com. Hosted on Cloudflare Pages, which rebuilds the site every time this repo changes.

## How it builds

- Cloudflare runs `python3 build.py` and publishes the `dist` folder.
- `posts.py` holds the posts. `build.py` holds the page layouts and the Grinch gift guide.
- `static/` is copied into the site as is: `assets.css` and `images/`.
- `links.json` holds your SiteStripe links. Anything in it replaces the Amazon search link on that product's button.

## Photos

Save blog photos into `static/images/` with the exact file names from the weekly photo prompts file (for example `game-night-setup-1.jpg`). Until a photo is there, the site shows a dark block in its place.

Each pick in a list post also gets its own photo, saved as `<post-slug>-item-N.jpg` (N is the pick's number, for example `last-minute-gifts-for-men-under-50-item-3.jpg`). It sits under that pick's heading. If an item photo is missing, nothing shows in its place.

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

## Product images

Every pick card shows Amazon's official product photo for its ASIN. The page asks `/api/covers` (in `functions/api/covers.js`), which gets the image address from The Bookish Girl's image service (Amazon Creators API, refreshed every 23 hours as Amazon requires). Images load straight from Amazon and link to the product. If an image isn't available, the card shows without one.
