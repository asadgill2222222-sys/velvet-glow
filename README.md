# Velvet Glow Ladies Salon

Static site for the ladies’ salon at Avenue Building, Shop 5, Al Taawun, Sharjah.

## Pages

- `about.html`
- `contact.html`
- `faq.html`
- `index.html`
- `inspiration.html`
- `process.html`
- `products.html`
- `services.html`
- `services/bridal.html`
- `services/colour.html`
- `services/facials.html`
- `services/hair.html`
- `services/nails.html`
- `services/threading.html`

The custom error page is `404.html`.

## Deployment

Import the repository into Vercel. Select Other for the framework, use the repository root and leave install and build commands empty. The output directory is `.`. The configured public URL is https://velvet-glow-ladies-salon.vercel.app/.

When the public origin changes, run `node scripts/set-site-url.mjs https://real-domain` and redeploy. This updates page metadata, the sitemap, robots.txt and this guide.

## Mobile performance

Responsive WebP images use srcset, sizes and explicit width and height. Each photographic hero has a matching responsive preload and fetchpriority set to high. Below the hero, images load lazily and decode asynchronously. The stylesheet uses self-hosted WOFF2 fonts with font-display set to swap. Each page preloads the display and body fonts used above the fold. JavaScript is deferred.

With the shared QA dependencies and Chrome available, run `node qa/check.mjs`, `node qa/sloplint.mjs` and `node qa/lh.mjs`. Mobile targets are 95–100 Performance and zero cumulative layout shift.

## Content notes

The owner still needs to confirm the WhatsApp number +971 52 135 6677. The 4.8 Google rating was read from Google Maps on 10 Dec 2026 and appears without a review count. The “Style inspiration” photographs are references, not the client’s work.
