# Portfolio visual identity

These assets use one consistent visual system for the profile and four featured engineering repositories. The diagrams are conceptual illustrations, not product screenshots.

- Social previews: 1280 × 640 PNG, solid background.
- Profile header: 1280 × 260 PNG; all essential information remains in the accessible text of the profile README.
- Navy background, Segoe UI typography, Consolas for technical labels, project-specific accents.
- Keep maturity labels accurate and preserve each project's existing branding, license and provenance.

Regenerate on Windows with Python and Pillow (13.0.0 was used for the initial build):

    python assets/brand/render.py

The generator uses the locally installed Windows fonts; font files are not included. It also writes SHA-256 values for the generated assets to manifest.json. The five social previews are configured separately in each repository's GitHub settings; updating the files here does not automatically replace those images.
