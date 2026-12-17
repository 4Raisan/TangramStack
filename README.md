# TangramStack

<img src="logo.svg" alt="TangramStack logo: seven tangram pieces forming one square" width="128" height="128">

**Small pieces. Complete systems.**

A growing collection of reusable software and infrastructure components extracted from real projects, with working implementations, architecture diagrams and practical explanations.

The logo is the seven classic tangram pieces in one square: two large triangles, one medium triangle, two small triangles, a square, and a parallelogram. The colors are dark navy, teal, and warm orange. The pieces suggest the kinds of work collected here. They are not a legend for specific folders.

Pieces arrive from real projects over time. Most future pieces will come from Rashen's own projects. A folder is a reserved place, not a finished component. Anything that is not extracted yet is marked that way.

A public view of how the pieces connect is planned, and not designed yet.

## How a component is structured

A finished component holds five things:

1. A working implementation.
2. An architecture diagram.
3. An explanation.
4. An integration example.
5. Limitations.

Nothing here is treated as complete without those five. Missing parts stay visible. Placeholder code is not added to fill a gap.

## Folder map

```
TangramStack/
├── application/
│   ├── github-updater/
│   └── download-manager/
├── backend/
│   ├── authentication/
│   └── rate-limiting/
├── infrastructure/
│   ├── terraform/
│   └── networking/
├── containers/
│   ├── docker/
│   └── compose/
├── automation/
│   └── ci-cd/
├── architecture/
└── README.md
```

Infrastructure, containers, and CI/CD are the least developed. Terraform, Docker, Compose, networking, and pipeline files are not invented here to look finished.

## License

Released under the [MIT License](LICENSE). Copyright 2026 Rashen Anupama.
