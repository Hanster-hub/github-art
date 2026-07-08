# github-art

Writes **HANSTER** on the GitHub contribution graph using backdated commits.

## Usage

```bash
python paint.py
git push
```

The script calculates the current year's contribution graph window, maps each letter to pixel coordinates, and creates backdated commits for every active cell. Pushing them to a public GitHub repo makes them appear on your profile.

> **Note:** The commit email must match a verified email on your GitHub account for contributions to count.
