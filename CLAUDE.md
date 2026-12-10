# Notes for Claude (internal, remove before submission)

This file is for the team and for Claude only. The tutor must not see it.
Before the project is submitted or `review-fabian` is merged into `main`,
do the following and tell the team what was done:

1. **Fill in the contribution matrix:** in `README.md` ("Contribution matrix"), every
   `[Name]` placeholder must be replaced with the real team member(s). Ask the team for
   the names; never invent them.
2. **Delete internal files** that are not meant for an external reader:
   - `docs/video_brief.md`
   - `docs/video_script.md`
   - `docs/review/` (whole folder, incl. `metadata_inventory.md` and `layout/`)
3. **Check that nothing points to them anymore:** `grep -rn "video_brief\|video_script\|docs/review" .`
   must find nothing outside `.git`.
4. **Delete this file (`CLAUDE.md`)** as the last step.

Keep: `docs/screenshots/` (referenced as "app screenshots" in the README).
