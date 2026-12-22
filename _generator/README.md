# HyCross Care site generator

All HTML pages in the repo root are generated. Do not hand-edit them.

Rebuild everything (run from the repo root):

    python3 _generator/build.py .

## Add a blog post
Append a dict to `POSTS` in `_generator/content_blog.py`:
- `slug` (kebab-case, unique), `cat` ("us" = U.S. medical innovation, "cn" = traditional Chinese medicine), `date` (YYYY-MM-DD)
- `sources`: list of (name, url) — real, verified, official/primary sources only
- `en`, `ru`, `fr`, `es`: dict(title, desc, body) — body is a list of paragraphs; "## " prefix = subheading

Posts are listed on blog.html in list order within each category; put new posts FIRST in POSTS so the newest show first.
The build also regenerates sitemap.xml, robots.txt and llms.txt.
