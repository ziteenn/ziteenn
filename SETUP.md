# mRoMeNxD animated profile

## 1. Create the profile repository
Create a **public** repository named exactly `mRoMeNxD`.

## 2. Put these files in it
Upload the whole project, including `.github/workflows/update-profile-art.yml`.

## 3. Generate the first contribution graph
Run locally:
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r scripts/requirements.txt
python scripts/fetch_contributions.py
python scripts/render_heatmap_svg.py
```

Then commit and push.

## 4. GitHub Actions
Open the repository's **Actions** tab and run **Update profile art** manually once.
After that it runs daily.

## 5. Change the profile later
- Replace `source-photo.jpg`
- Regenerate `source-prepped.png` / `ascii-portrait.svg`
- Edit `info-card.svg` or the generator if you want different content.
