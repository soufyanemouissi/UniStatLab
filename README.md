# UniStatLab

UniStatLab is an open-source scientific software project in its initial development stage, intended to provide a modular environment for applied mathematics, statistical computing, and multivariate data analysis. Its planned methods include Principal Component Analysis (PCA) and Correspondence Analysis (CA/AFC).

## Vision

UniStatLab aims to provide a reliable, transparent, and reproducible scientific computing environment for researchers, students, and academic institutions.

The project focuses on implementing mathematical and statistical methods with clearly documented foundations, numerical algorithms, and validation procedures.

## Scientific Scope

The planned development areas include:

- Statistical data analysis.
- Principal Component Analysis (PCA).
- Correspondence Analysis (CA / AFC).
- Numerical and computational methods.
- Reproducible mathematical and statistical experiments.
- Practical applications and case studies based on traceable, appropriately licensed datasets.

## Scientific Principles

UniStatLab is developed around the following principles:

- Mathematical transparency and rigorous definitions.
- Reliable numerical implementation.
- Reproducibility of computational results.
- Automated testing and systematic scientific validation.
- Clear documentation of assumptions and limitations.
- Practical applications with documented data provenance, preprocessing, results, interpretations, and limitations.
- Separation between scientific computing and user interfaces.

## Architecture

UniStatLab is designed as a modular Python scientific software package with a clearly separated architecture.

The planned architecture distinguishes:

- Core data structures and validation.
- Statistical and mathematical methods.
- Numerical computing components.
- Results, diagnostics, and scientific reporting.
- Testing and validation infrastructure.

Optional interfaces and applications will remain separate from the scientific core to preserve flexibility, maintainability, and reusability.

The detailed proposed architecture is documented in [`docs/architecture.md`](docs/architecture.md).

## Languages

The planned user-facing languages are:

- English
- French
- Arabic

## Development Status

UniStatLab is currently in its initial development stage.

The project foundation has been established, and the proposed scientific architecture and initial software verification procedures are documented.

The scientific methods listed in the Scientific Scope
and Development Roadmap are planned capabilities.
They have not yet been implemented, tested, or
scientifically validated.

The existing package foundation has undergone
initial software verification. The scope and results
of these checks are documented in
[`docs/testing.md`](docs/testing.md).

Implementation will proceed incrementally, beginning with mathematical specifications and software foundations.

For further details, see:

- [`docs/architecture.md`](docs/architecture.md)
- [`docs/testing.md`](docs/testing.md)

## Development Roadmap

1. Establish project architecture and scientific specifications.
2. Develop the data processing and statistical foundations.
3. Implement and validate PCA, including a documented practical application.
4. Implement and validate Correspondence Analysis, including a documented practical application.
5. Build testing, benchmarking, and reproducibility tools.
6. Develop documentation, examples, and optional interfaces.

## Research and Citation

Citation metadata is provided in the [`CITATION.cff`](CITATION.cff) file.

The project includes a documented software testing and verification report in [`docs/testing.md`](docs/testing.md).

Stable software releases will be archived with version-specific citation metadata and persistent identifiers when they are ready for public distribution.

No release-specific DOI is currently claimed.

## License

UniStatLab is distributed under the Apache License, Version 2.0.

See the [LICENSE](LICENSE) file for the complete license text.
