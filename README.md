# Nipa Tutorials

A responsive static single-page website. No build step, external libraries, server, or paid hosting required.

## To preview
Open index.html in a browser. All navigation, filters, FAQ accordions and the enquiry form work locally. A network connection is needed to open WhatsApp.

## Publish on GitHub Pages
1. Create a public GitHub repository (for example, nipa-tutorials).
2. Upload index.html, robots.txt, sitemap.xml, llms.txt, llm.txt, llms-full.txt, about.md and .nojekyll to its root folder and commit.
3. Open Settings > Pages. Under Build and deployment, select Deploy from a branch, choose main and /(root), then Save.
4. Once GitHub Pages finishes deploying, use the URL shown in Settings > Pages.

## Before publishing
- Confirm the phone number +91 98700 45699 with Professor Nipa Modi.
- Exact address, demo information, fees, individual batch timings and YouTube membership link are intentionally not given. Add them only when confirmed.
- A teacher photo has not been supplied; the site uses a monogram and classroom-themed illustration instead.

## Maintenance
Edit index.html in any text editor. All styles and JavaScript are included in the same file. The FAQ uses standard HTML details and summary elements. The enquiry form opens a prefilled WhatsApp message and stores no information. Batch enquiries include class type and start/end selectors for school and preferred tuition timings. Focused concept enquiries require a subject and exact concept; parent phone and email are optional on both forms. Video access is arranged by Professor Nipa Modi, not automatically sent by the website.

## AI-readable information
Upload both llms.txt and llm.txt to the repository root alongside index.html. These plain-text documents contain the public business information and may assist AI tools that choose to read them. They do not guarantee crawling, indexing or recommendations. Update them whenever business details change.


## Search and AI discovery setup

The page contains static semantic HTML, location-specific metadata, an organization/teacher/service/FAQ JSON-LD graph, accessible links, and plain Markdown. All search and user-retrieval bots are permitted by the included robots policy; training crawlers have not been opted out.

**URL setup completed:** The live site is https://nipamodi.github.io/NipaTutorials/. The canonical URL, schema IDs, sitemap and machine-readable files have been finalized. The script is included for any future URL or content changes:

    python3 setup_seo.py https://nipamodi.github.io/NipaTutorials/

The current public URL is already configured. If the public URL changes, use the new actual URL. This generates sitemap.xml with an absolute canonical homepage URL, adds the Sitemap directive to robots.txt, inserts the canonical / Open Graph URL metadata and resolves JSON-LD entity IDs. If you know the actual first-publication date, pass --published YYYY-MM-DD; optionally pass --modified YYYY-MM-DD when the content is updated. The script can safely be run again. Upload the generated sitemap.xml as well. The script itself is a local setup utility and need not be uploaded.

**GitHub Pages note:** If your URL includes a project path, a robots.txt inside that repository is not the host-level robots.txt. Crawlers look at https://YOUR-USERNAME.github.io/robots.txt. Check the host-root robots.txt and any existing rules before editing it; a dedicated custom domain or user/organization Pages root can serve the policy at the correct path. If other projects share the host, avoid overriding their rules.

**After publishing:**
1. Open the public homepage, sitemap.xml, llms.txt, llms-full.txt and about.md in a browser. Verify that each responds with HTTP 200 and no sign-in or bot challenge.
2. Verify the host-root robots.txt and confirm the AI search crawlers are not blocked. If a custom CDN/WAF is used, check current official crawler IP ranges and authenticated bot rules. Do not blanket-disable security or trust a spoofable User-Agent alone.
3. Submit the sitemap in Google Search Console and Bing Webmaster Tools, and use URL inspection to check that the homepage is indexable.
4. Check live JSON-LD in Schema.org's validator and Google's Rich Results Test. FAQ markup is provided as descriptive data, not a promise of FAQ rich results.
5. Measure actual TTFB and page performance after publication; this page is designed as a light static file without external runtime dependencies. Maintain accurate business listings and earn relevant legitimate backlinks; do not fabricate them.
6. Keep source information, modification dates and the Markdown/text files aligned with the live site.

### Official setup references
- OpenAI crawler controls: https://developers.openai.com/api/docs/bots
- Perplexity crawlers: https://docs.perplexity.ai/docs/resources/perplexity-crawlers
- Anthropic crawler controls: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- Robots file location: https://developers.google.com/crawling/docs/robots-txt/create-robots-txt
- Sitemap: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- Structured data quality: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- GitHub Pages site URLs: https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages

No crawler policy, schema markup, sitemap or llms.txt file guarantees indexing, AI citations, or rankings.
