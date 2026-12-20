# Working on TangramStack

TangramStack collects reusable software and infrastructure from working projects, primarily Rashen's own. Read the [catalog](README.md#component-catalog), the affected area and component READMEs, and [CONTRIBUTING.md](CONTRIBUTING.md) before changing a component.

## Decide what belongs here

- Trace the proposed extraction to a working source. If you cannot identify one, leave the folder marked **Not extracted yet**. Never invent code, a diagram, or sample configuration to fill it.
- Use the closest existing area. Add a new area only when none fits. Keep each component's diagram with its code. Reserve [architecture/](architecture/) for material shared across components.
- Apply the [five completion checks](CONTRIBUTING.md#when-is-a-component-complete). For a partial extraction, name the missing items. Update the component, area and root READMEs together when status changes.
- Preserve attribution. Keep credentials, private endpoints and source-project data out of the published files.

## Banner style

Use the approved glass SVG theme for all new or revised banners across TangramStack, including root, area and component READMEs. Use rounded translucent panels, transparent corners, subtle gradients, a gentle animated light sweep and a topic-specific icon. Check light and dark themes and disable motion for reduced-motion preferences. Follow application/github-updater/assets/banner.svg and application/dependency-updater/assets/banner.svg.

## Verify the change

- For an extraction, follow its integration example outside the original project when possible. Report the command, observed result and anything still unverified. Distinguish evidence from the source project from checks run here.
- For documentation, compare claims with tracked files, follow relative links and anchors, and inspect the rendered result. A reserved folder is not evidence of a working component.
- Review the staged diff and run `git diff --cached --check`. Keep unrelated changes out of the commit.

## Commit and publish

Work on `main` unless asked to use another branch. Commit and push only when authorized. Use small commits with one concern each and a plain imperative subject. For publication, confirm the destination, push to `origin main` and verify the remote commit matches the intended local head. Never force-push.

## Leave for later

- Wait for a specific request before designing the public site, page or diagram showing how pieces connect.
- Defer a code of conduct, security policy and CI workflows until there is code to support.
- Terraform, networking, Docker, Compose and CI/CD follow the same extraction rule. Keep their folders reserved until real configuration is available.
