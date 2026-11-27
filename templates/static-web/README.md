# Static Web Application Template

A minimal, zero-cost, zero-dependency starter for static websites and frontend projects using **HTML5**, **CSS3**, and **vanilla JavaScript**.

## What Is Included

```text
static-web/
├── README.md      # Setup, preview, and verification instructions
├── .gitignore     # Excludes .env* and OS/editor temp files (keeps .ai/ and .agents/)
├── index.html     # Semantic HTML5 page with SEO metadata and skip link
├── styles.css     # Mobile-first CSS3 with system fonts and 768px breakpoint
└── app.js         # Minimal vanilla JS (accessible nav toggle & footer year)
```

## How to Copy into a New Project

1. Create your project folder and copy all files from `templates/static-web/` (including dotfiles like `.gitignore`):
   ```powershell
   New-Item -ItemType Directory -Force -Path "D:\Projects\my-static-site" | Out-Null
   Get-ChildItem -Force "D:\Projects\DevForge-AI\templates\static-web" | Copy-Item -Destination "D:\Projects\my-static-site" -Recurse -Force
   ```
   *(If using File Explorer, enable **View → Show → Hidden items** before copying.)*
2. Copy `templates/ai-memory/.ai/` into `<your-project>/.ai/` for shared project memory.
3. Connect your preferred AI environment:
   - **Google Antigravity:** Copy `AGENTS.md`, `core/`, `agents/`, and `.agents/` into `<your-project>/` (see `adapters/antigravity/README.md`).
   - **OpenCode (V2):** Copy `AGENTS.md`, `core/`, `agents/`, `.agents/skills/`, `adapters/opencode/opencode.json`, and `adapters/opencode/.opencode/` into `<your-project>/` (see `adapters/opencode/README.md`).
4. Replace the `[TODO]` placeholders in `index.html` and `.ai/` for your project.

## Local Preview (No Installs Required)

- **Option 1 (Quickest):** Double-click `index.html` to open it directly in your browser.
- **Option 2 (Local HTTP Server with Python 3):**
  Open PowerShell or a terminal in your project root folder, then run:
  ```powershell
  python -m http.server 8000
  ```
  Then open `http://127.0.0.1:8000` in your browser. Press `Ctrl + C` in the terminal to stop the server.

## Simple Verification Checklist

1. Open Browser DevTools (`F12`) → **Console**: confirm `0` JavaScript errors.
2. Press `Tab` through the page: confirm the **Skip to main content** link, navigation button, and links show clear focus outlines.
3. Resize the browser to mobile width (`375px`): click **Menu** and confirm the navigation opens/closes and `aria-expanded` toggles between `true` and `false`.
4. Confirm the footer shows the current year and `<title>` / `<meta name="description">` in `index.html` are updated for your site.
