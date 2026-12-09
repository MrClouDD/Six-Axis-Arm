# A Low-Cost Six-Axis Robot Arm for GGC

Source for the project site: **https://mrcloudd.github.io/six-axis-arm/**

A six-axis robot arm built by hand from Annin Robotics' open-source AR4 MK5 design, as a research
platform for Georgia Gwinnett College. The site has a page on the arm, a page on earlier robots and an operating guide
for students.

## Editing the site

Pages are Markdown files (`index.md`, `arm.md`, `earlier-robots.md`, `credits.md`, `guide/`, `troubleshooting.md`).
Edit them on GitHub or locally. GitHub Pages rebuilds the site on every push to `main`.

## Building and checking locally

Needs Ruby with headers (`sudo apt install ruby-dev`), Bundler (`gem install --user-install bundler`),
ImageMagick, poppler-utils and ffmpeg.

```bash
bundle config set --local path vendor/bundle
bundle install
bash scripts/check.sh                 # build + all checks; must pass before every push
bundle exec jekyll serve              # preview at http://127.0.0.1:4000/six-axis-arm/
bundle exec jekyll serve --unpublished  # also shows guide pages not yet published
```

`scripts/check.sh` fails if:

- any page is missing the Annin Robotics credit and non-endorsement footer;
- any file under `assets/` is not listed in `assets/provenance.csv` as Ajitesh Sandhu's own;
- any image or video still carries EXIF or location metadata;
- any CAD file (`.stl`, `.step`, `.stp`) is in the repo;
- any published page still contains a `CONFIRM:` marker (an unchecked guide step);
- any internal link or image is broken.

## Rules for images

Only photos, videos and diagrams made by Ajitesh Sandhu. **Never** add images from the Annin
Robotics AR4 MK5 manual, Annin Robotics CAD/STL files or logos: Annin's license does not allow
re-hosting them. Link to Annin Robotics' own pages instead. `scripts/prepare_media.sh` regenerates
the images and the hero video, and strips metadata.

## License

Text and photos © 2026 Ajitesh Sandhu, CC BY 4.0. See [LICENSE](LICENSE). Built from the
open-source AR4 MK5 design by Annin Robotics, used under the Annin Robotics Open Source
Non-Commercial License. This project is not affiliated with or endorsed by Annin Robotics.
