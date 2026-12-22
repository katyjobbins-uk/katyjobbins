# Import from permanentmakeuptraining.co.uk

These scripts copied the news posts, testimonials and extra pages from the original site into `source/data/news.json`, and its images into `site/assets/news/`. `source/v2/more.py` turns that data into pages during the normal build.

1. Download the pages listed in the original site's sitemaps (`page-sitemap.xml`, `post-sitemap.xml`, `dt_testimonials-sitemap.xml`) into a work folder (`p/`, `posts/`, `testi/`).
2. `python scrape.py <work>` cleans the posts and testimonials into `scraped.json`; `python pages.py <work>` does the same for the pages.
3. Download and convert the images to WebP (max 760px wide), recorded in `nmap.json`.
4. `python prep.py <repo>` (run from the folder that holds `<work>`, named `pmt`) writes `source/data/news.json`, copies the images, and removes Katy's own prices (the `CUTS` list).

The text is kept word for word apart from those prices.
