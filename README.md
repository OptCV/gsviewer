# Splat / Motion — fixed GitHub Pages viewer

## Update your existing GSviewer repository
1. Extract the ZIP and copy its contents into your existing local repository root, replacing the supplied files. Include the hidden `.github` directory and `.gitignore`. Keep the existing `.git` directory and any model files you want to retain.
2. Commit and push to your default branch. In Settings → Pages, use GitHub Actions as the source. The included Publish Splat Viewer workflow generates the model library on every default-branch push.
3. Check the Actions tab for a successful deployment, then visit https://optcv.github.io/GSviewer/?v=2 (or use your own Pages URL). If a stale page appears, refresh or use a new private tab.

## Use the viewer
- Wait for Ready, then use Open model to select a downloaded single-file Gaussian splat, or choose a hosted model. Local files stay on the device; they are not uploaded by the viewer.
- Add hosted files directly to `models/`. Only selected assets are loaded. No model is included in this ZIP. GitHub Pages is public; hosted models can be downloaded by visitors. Keep files below GitHub's 100 MiB regular Git limit (25 MiB through the browser upload interface); Pages sites have a 1 GB limit. Use compressed exports and avoid Git LFS pointers.
- Drag or enable tilt, hold the phone at a comfortable neutral position, and use Recenter to recalibrate. Dragging switches tilt off. Both modes are limited to a radial 45° cone around the fixed front, including diagonals.
- Glass on/off toggles a real Three.js plane in front of the centered model. Its transparent Fresnel/highlight shader approximates glass, not optical refraction.
- Internet access and WebGL 2 are required. Mobile sensors require HTTPS and browser permission. Large splats may exceed mobile GPU memory. Generic PLY point clouds and meshes are not necessarily valid Gaussian splats.

## Local test
Run `python3 scripts/build_catalog.py` then `python3 -m http.server 8000` from this directory and open http://localhost:8000. Regenerate the catalog after changing models. To stage a static site use `python3 scripts/build_catalog.py --site` and publish `_site/`.

## Embed
Use your own viewer URL with `allow="accelerometer; gyroscope; fullscreen"` on an iframe. Both pages should use HTTPS and allow sensor permissions. Test directly in a top-level tab first. The Original model link is a reference only.

## Configuration
`CONFIG` in index.html sets initial asset rotation (default [180,0,0]), glass appearance, tilt signs, damping and optional defaultModelUrl (e.g. './models/model.sog'). The model's initial orientation may differ from its SuperSplat preset. Auto framing uses bounds of splat centers; crop outliers if necessary.

## Fixes in this package
- Import map now includes `three/addons/`, matching the official Spark 2.4.0 example at https://sparkjs.dev/docs/ . Three.js remains pinned to 0.180.0.
- A real Open model button calls the native file input synchronously; it stays disabled until the rendering engine is ready. Initialization failures show an unavailable library rather than an endless loading message.
- Mobile button layout and empty-state positioning adjusted.

This package was reconstructed from the public GSviewer source. JavaScript syntax and static catalog generation can be checked locally; actual GPU rendering, sensor permissions and Pages deployment require a live browser and are not verified here.
