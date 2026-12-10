# Background photo (optional)

Drop a single image into this folder called `background.jpg` (or `.jpeg`, `.png`, `.webp`).
The app displays it as a backdrop on every page, with a light overlay that keeps the content
legible. Without an image, the background stays light grey.

- Size: roughly 1920 px wide, JPG or WebP, preferably under 500 KB, since it is loaded on every visit.
- Choose a calm image without busy detail, so text placed on top stays easy to read.
- Make sure you are allowed to use the image (your own photo, or one under the Unsplash / Pexels
  licence), and name its source in the credits of the main README.

Code: `_background_css()` in `utils/ui.py`; static file serving is switched on in
`.streamlit/config.toml` (`enableStaticServing = true`).

Current photo: "Modern gym with treadmills and large windows" by Aalo Lens on Unsplash
(Unsplash License): https://unsplash.com/photos/uYnHRrm63uo
