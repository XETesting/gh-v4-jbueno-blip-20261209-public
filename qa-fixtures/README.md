# QA fixtures for the GitHub connector V4 workflow

Files here exist only so the GitHub V4 QA workflow has data to read. They are not part of Meridian.

- `dependabot/` pins packages with published advisories so Dependabot raises alerts.
- `code-scanning/` holds two intentionally vulnerable files so CodeQL raises alerts. Never import, run, or deploy them.

The full fixture map (issue, PR, discussion, release, and run numbers) is added once seeding finishes.
