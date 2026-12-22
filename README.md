# Katy Jobbins website

The redesigned website for Katy Jobbins and the Permanent Makeup Training Academy. It combines the content of katyjobbins.com and permanentmakeuptraining.co.uk in one 15-page static site.

## What is here

- `site/`: the finished website. Open `site/index.html` in a browser to view it, or upload the contents of this folder to any web host.
- `source/`: the Python scripts and content that generate the HTML pages.

## Changing the site

- Styles and behaviour: edit `site/assets/site.css` and `site/assets/site.js` directly.
- Page content: edit `source/build.py` or `source/data/content.json`, then regenerate the pages:

  ```
  cd source
  python3 build.py
  ```

  This overwrites the HTML files in `site/`, so do not edit those by hand.
- Images: `fetch.py` downloads the originals from the live sites into `source/raw/`, and `conv.py` (needs Pillow) converts them to WebP in `site/assets/img/`.
- `verify.py` lists any original wording that does not appear in the generated pages.

## Before going live

- The enquiry forms open an email draft. They need connecting to a form or mail service to send directly.
- The gift voucher button links to the current PayPal page.
- Blog, press, privacy and terms link to the existing live sites.
