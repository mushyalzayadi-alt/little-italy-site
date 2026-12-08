# Site tools

`blog.py` builds blog posts in the site's style.

Add a post:

```python
import sys; sys.path.insert(0, 'tools'); from blog import *
post(slug, title, h1, desc, 'YYYY-MM-DD', image, image_alt, html_paragraphs,
     cta_text, cta_href, cta_label, [(source_name, source_url), ...])
rebuild_index(); relink_footers(); sitemap()
```

Images available in `/images/`: storefront-night.jpg, candy-wall.jpg, chips-wall.jpg, shop-interior.jpg.
