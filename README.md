# Emma Rose Mcdonnell: artist portfolio

Portfolio site for an artist and scenic designer, with sections for 2D & 3D art, video & sound (including installation stills), scenic design by show, an artist bio and a contact page.

The whole site is a single self-contained page, `index.html`, with no build tools or frameworks. Everything on it (text, sections, works, shows, photos) comes from one content file, so changing the site means changing that file.

## Repository layout

| Path | What it is |
| --- | --- |
| `index.html` | The built site. This is the file that gets hosted. Don't edit it by hand. |
| `src/template.html` | Page design, styles and code. The content is filled in where `__CONTENT__` appears. |
| `src/content.json` | All site content: name, homepage text, email, sections and every work. |
| `scripts/build.py` | Builds `index.html` from the template and the content file. |
| `images/`, `media/` | Photos and video files for the site when it's hosted from this repo. |

## Editing content

1. Edit `src/content.json`.
2. Run `python3 scripts/build.py` (Python 3, nothing to install).
3. Open `index.html` in a browser to check it, then commit both files.

To use a photo from this repository, put it in `images/` and use its path as the image value, for example `"img": "images/tidewater.jpg"`. Videos go in `media/` (MP4 or WebM), for example `"video": "media/undertow.mp4"`. Any work without an image keeps its drawn placeholder.

`python3 scripts/build.py --check` reports whether `index.html` matches the template and content; it's useful in CI.

## The built-in editor (Claude-hosted version)

The page has an owner-only editor at `#admin`, linked as **Edit site** in the footer. It adds, removes and reorders sections and works, uploads photos and videos, and publishes changes. It only works where the page is hosted as a Claude artifact, because uploading and publishing use that platform. Anywhere else, visitors never see the link and the page opens as a normal site.

Photos uploaded through that editor are stored on the Claude platform and referenced by an upload ID. They don't load on other hosts, so for a site hosted from this repository, put photos in `images/` instead.

To bring editor changes back into the repo, save the published page's HTML, then run:

```
python3 scripts/build.py --extract path/to/saved-page.html
python3 scripts/build.py
```

## Hosting

`index.html` is a static file, so any static host works (GitHub Pages, Netlify, Cloudflare Pages, Vercel).

For **GitHub Pages**, open the repository's **Settings → Pages**, set the source to **Deploy from a branch**, then choose `main` and `/ (root)`. The site is published at `https://<username>.github.io/artist_portfolio/`, and you can set a custom domain on the same page.

## Contact form

The form doesn't need a server. It writes the visitor's message as an email addressed to the email in `site.email`, then opens it in their email app, with a copy button as a fallback. To have messages delivered straight to an inbox instead, connect the form to a form service such as Formspree or Netlify Forms.

## Content reference

`site`: `name`, `tagline`, `email`, `location`, `heroImg`, `note` (homepage small print), `footer` and `social` (one `Label | https://link` per line).

Each entry in `sections` has an `id`, a `type`, `on` (shown or hidden), a `nav` menu label, a `title`, an `intro` and a homepage `card` line. The menu follows the order of `sections`.

| `type` | Content |
| --- | --- |
| `art` | `items`: `t`, `k` (`2D`/`3D`), `med`, `size`, `y`, `desc`, `img` |
| `media` | `videos` (`t`, `f`, `d`, `y`, `x`, `img`, `video`, `link`), `audio` (`t`, `f`, `d`, `y`, `link`), `installs` (`t`, `w`, `images[]`) |
| `scenic` | `shows`: `id`, `t`, `v`, `y`, `role`, `dir`, `light`, `c`, `images[]` (`img`, `cap`) |
| `about` | `statement`, `bio` (blank line between paragraphs), `portrait`, `facts[]` (`title`, `lines`) |
| `contact` | `intro`, `types` (one inquiry type per line) |
| `gallery` | `items`: `t`, `cap`, `img` |

Links must start with `https://`. A `draw` field on a work describes its placeholder drawing and can be removed once a real photo is in place.
