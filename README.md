# Emma Rose Mcdonnell: artist portfolio

Portfolio site for an artist and scenic designer, with sections for 2D & 3D art, video & sound (including installation stills), scenic design by show, an artist bio and a contact page. GitHub Pages hosts it, and its built-in editor saves straight to this repository, so no other service is needed.

- **Site:** https://nomy950.github.io/artist_portfolio/
- **Editor:** https://nomy950.github.io/artist_portfolio/admin/

## How it works

```
content/content.json ──┐
src/template.html ─────┼─ scripts/build.py ─▶ _site/ ─▶ GitHub Pages
images/, media/ ───────┘        (runs in GitHub Actions on every push to main)
```

- `content/content.json` holds everything on the site: name, homepage text, email, sections and every work.
- `src/template.html` holds the design, styles and code, plus the editor. The content is filled in where `__CONTENT__` appears.
- `images/` and `media/` hold the photos and videos the content points to.
- `.github/workflows/deploy.yml` builds and publishes the site whenever `main` changes.

## One-time setup

1. **Turn on Pages.** In the repository, open **Settings → Pages** and set **Source** to **GitHub Actions**. The next push, or a manual run of *Build and deploy site* under **Actions**, publishes the site.
2. **Set up the editor password.** Open `/admin/`. On the first visit it asks for a GitHub access token and a new password; the page walks through creating the token. In short: create a [fine-grained token](https://github.com/settings/personal-access-tokens/new) with access to only this repository, **Contents: Read and write**, and optionally **Actions: Read-only** so the editor can report when changes are live. After that, signing in takes only the password.
3. **Optional: add a custom domain** under **Settings → Pages**.

## Editing the site (site owner)

Open `/admin/`, sign in with the password, make changes and press **Publish**. The editor can:

- edit the name, homepage text, contact email, location, footer and social links
- add, remove, hide, rename and reorder sections (the editor's order is the menu's order)
- add, edit, reorder and remove artworks, videos, sound works, installations and shows
- upload photos (JPEG, PNG, WebP or GIF, up to 20 MB) and videos (MP4 or WebM, up to 50 MB)
- preview unpublished changes on the real pages before publishing
- change its own password (**Password & sign-in**)

Text fields have **B**, **I** and **U** buttons: select text and click one. The text is stored as `**bold**`, `*italic*` and `__underline__`, and the site shows it formatted.

Artworks and gallery items take a main photo plus **More photos**; picking several files for the main photo fills both. Visitors see the extra photos as thumbnails when they open the piece.

Sound works play inside the site, in a player that opens under the track. Upload an MP3, M4A, WAV or OGG file (up to 50 MB), or paste a Google Drive file link (shared as *Anyone with the link*) or a SoundCloud track link.

Each **Publish** becomes one commit to `main` (content plus any new files), and the site updates about a minute later. Unpublished changes are saved in the browser. If someone else changed the content after the editor was opened, it warns before overwriting.

For anything over 50 MB, paste a **Google Drive, YouTube or Vimeo** link in the video's link field instead of uploading. The video then plays inside the site's own viewer, and the editor confirms when it recognizes a link. For Google Drive, link to the file itself (not a folder) and set its sharing to **Anyone with the link**. GitHub isn't built for large video files, and the repository should stay well under 1 GB.

## How password sign-in works

GitHub Pages has no server to check a password, so the password works by locking the GitHub token. When the password is set, the browser encrypts the token (AES-GCM, with a key derived from the password using PBKDF2-SHA256 at 600,000 iterations) and saves only the encrypted result to `content/editor-access.json`. Signing in decrypts it in the browser. Neither the token nor the password is ever stored in readable form.

Because the encrypted file is public, the password is the only protection, so use a long one (the editor requires at least 12 characters). To change the password, use **Password & sign-in** in the editor.

When the token expires, the editor reports it after the password is entered. Choose **Set a new password with a GitHub token** on the sign-in page and paste a new token. The same option resets a forgotten password. To revoke editor access immediately, delete the token on GitHub; the password then stops working.

## Developing

```
python3 scripts/build.py              # build into _site/
python3 -m http.server -d _site 8000  # preview at http://localhost:8000
python3 scripts/build.py --check      # validate content only
```

Only Python 3 is needed. The build warns about any photo or video path in the content that doesn't exist in the repository.

The editor and the developer both commit to `main`, so pull before working (`git pull --rebase`) to pick up the owner's latest edits to `content/content.json`. Changes to code (`src/`, `scripts/`, workflow) and to content rarely conflict.

The repository the editor saves to is set in `src/template.html` (`const CFG = {owner, repo, branch, path}`). Update it if the repository is renamed or moved.

## Content reference

`site`: `name`, `logo` (monogram; defaults to initials), `theme` (`Light` or `Dark`), `heroImg` (homepage cover photo), `heroLabel` (line above the name; defaults to "Art by"), `tagline` (description for search engines and link previews; not shown on the page), `email` (shown on the contact page), `formTo` (where contact-form messages go), `location`, `footer` and `social` (one `Label | https://link` per line).

The homepage is just the full-screen cover: photo, menu, the `heroLabel` line and the name. The work lives on the section pages.

Each entry in `sections` has an `id`, a `type`, `on` (shown or hidden), a `nav` menu label, a `title`, an `intro` and a homepage `card` line.

| `type` | Content |
| --- | --- |
| `art` | `items`: `t`, `k` (`2D`/`3D`), `med`, `size`, `y`, `desc`, `img`, `more[]` (`img`, `cap`) |
| `media` | `videos` (`t`, `f`, `d`, `y`, `x`, `img`, `video`, `link`), `audio` (`t`, `f`, `d`, `y`, `file`, `link`), `installs` (`t`, `w`, `images[]`) |
| `scenic` | `shows`: `id`, `t`, `v`, `y`, `role`, `dir`, `light`, `c`, `images[]` (`img`, `cap`) |
| `about` | `statement`, `bio` (blank line between paragraphs), `portrait`, `facts[]` (`title`, `lines`) |
| `contact` | `intro`, `types` (one inquiry type per line) |
| `gallery` | `items`: `t`, `cap`, `img`, `more[]` (`img`, `cap`) |

Photo and video values are repository paths such as `images/tidewater.jpg` or `media/undertow.mp4`. Links must start with `https://`. A `draw` field describes a work's placeholder drawing, which shows until a real photo is added.

## Contact form

Messages from the contact form are emailed through [FormSubmit](https://formsubmit.co) to the address in `site.formTo` (set under Site settings → *Contact form sends to*). No account is needed. The first message sent from the live site triggers an activation email to that address, and its link has to be clicked once before messages are delivered. FormSubmit then offers a private alias string, which can replace the address in `formTo` so the address isn't visible in the page's code. If sending fails, visitors are offered a ready-made email to send themselves.
