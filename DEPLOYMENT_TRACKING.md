# Deployment Tracking

## Hosted demo checks (2026-12-17)

| Project | Previous hosting | Observed status | Reproduction path |
| --- | --- | --- | --- |
| Automated Report Generator | Streamlit Community Cloud | Both previously advertised Streamlit URLs returned HTTP 303 to the platform's authentication flow. No public demo verified. | [Run locally with bundled synthetic data](automated-report-generator/README.md#try-the-local-demo) |
| Document Intelligence System | Render | Previously listed URL returned HTTP 503. | [Local setup](document-intelligence/README.md) |
| Task Management System | Vercel | Both previously listed deployment URLs returned HTTP 302 to Vercel authentication. | [Local setup](task-manager/task-manager-frontend/README.md) |

These were unauthenticated checks, not evidence of a failed authenticated deployment.
No hosting settings or deployments were changed.

## Screenshots Checklist
- [x] Portfolio banner image (`assets/portfolio-banner.png`)
- [x] Project thumbnail 1 (`assets/project-thumbnails/automated-report-generator.png`)
- [x] Project thumbnail 2 (`assets/project-thumbnails/document-intelligence-system.png`)
- [x] Project thumbnail 3 (`assets/project-thumbnails/task-management-system.png`)
- [ ] Automated Report Generator live demo homepage screenshot
- [ ] Document Intelligence System live demo homepage screenshot
- [ ] Task Management System live demo homepage screenshot

## Deployment Notes
- Replace all TBD demo URLs with production links immediately after deployment.
- Keep this file updated after every deployment attempt.
- Add timestamped deployment logs if any release fails.
