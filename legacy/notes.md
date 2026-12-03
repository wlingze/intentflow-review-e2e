# Legacy settings notes

The settings loader lives in `legacy/settings.py` while the service is being
split out of the old review harness.

## Migration checklist

- Move the loader to `app/settings.py`.
- Rename the `PLAYGROUND_*` variables only after the deployment manifest is updated.
- Keep `sqlite:///playground.db` as the local default.
- Delete this note when the move lands.

## Why it is still here

The old harness imports `legacy.settings` directly. The rename PR updates the
import path in one step so reviewers can see how intentflow renders a moved
file and a deleted companion document.
