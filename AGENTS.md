# Notes for agents

This repository collects reusable software and infrastructure pieces taken from real projects. Most future pieces will come from Rashen's projects. Do not invent a component, a diagram, or sample infrastructure so that a folder looks done.

## Adding a component

Add a component only from a real working project. If it is not already running somewhere, leave the folder marked as not extracted yet.

Put the piece in the closest existing area: `application`, `backend`, `infrastructure`, `containers`, `automation`, or `architecture`. Add a new folder only when none of those fit.

A finished component has five parts:

- a working implementation
- an architecture diagram
- an explanation
- an integration example
- limitations

If any part is missing, say so in that component's README. Do not call the piece complete. Do not add placeholder source code.

## Commits

Work on `main`. Make small commits, one concern each, with a plain imperative subject. Do not open a feature branch unless someone asks. Push to `origin main` when the work is ready. Do not force-push.

## What to leave alone

Do not start a site, page, or diagram whose job is to show how the pieces connect. That public view is planned and not designed. Wait until someone asks for it.

Do not add a code of conduct, a security policy, or CI workflows until there is code to protect.

Terraform, Docker, Compose, networking, and CI/CD are the least developed areas. Do not fill them with example configuration.
