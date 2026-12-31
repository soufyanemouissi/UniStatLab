# UniStatLab — Software Testing and Verification Report

## 1. Introduction

This document provides a technical record of the
software testing, package verification, distribution
inspection, installation procedures, and continuous
integration activities performed for UniStatLab.

Its purpose is to establish a transparent,
reproducible, and evidence-based record of the
project's software foundation.

This report distinguishes between:

- Implemented and executed verification procedures.
- Observed test results.
- Known technical limitations.
- Planned verification activities.

No unexecuted test or unverified scientific result
is presented as completed work.

## 2. Project Identification

| Property | Recorded value |
|---|---|
| Project name | UniStatLab |
| Python distribution | unistatlab |
| Development version | 0.1.0.dev0 |
| Minimum Python requirement | >=3.11 |
| Build backend | Setuptools |
| Software license | Apache-2.0 |
| Source layout | src/ |
| Repository | https://github.com/soufyanemouissi/UniStatLab |

The project is currently in its initial development
stage.

## 3. Verification Environment

### 3.1 Interactive Verification Environment

Initial interactive verification was conducted
using the hosted Google Colab environment.

Recorded environment:

- Python: 3.13.18
- Setuptools: 84.2.1
- Build frontend: 1.6.1
- Operating environment: Google Colab

The project repository was retrieved directly
from GitHub.

### 3.2 Verified Source Revision

The repository update used for the distribution
rebuild and subsequent installation verification
included the following commit:

- Abbreviated commit: e44f756
- Update: inclusion of CITATION.cff in the
  source distribution.

### 3.3 Continuous Integration Environment

GitHub Actions was configured to execute the
automated workflow on Ubuntu-hosted runners.

The configured Python versions were:

- Python 3.11
- Python 3.12
- Python 3.13
- Python 3.14

All four matrix jobs in the second recorded
workflow run completed successfully.

## 4. Package Foundation Testing

The initial package test suite contains six tests.

The tests cover:

1. Package import and source location.
2. Installed distribution version.
3. Essential project metadata.
4. Public project URLs.
5. Required repository files.
6. Apache License identification.

The tests were executed using:

    python -m unittest discover -s tests -v

### 4.1 Initial Execution

Recorded result:

- Tests executed: 6
- Tests passed: 6
- Tests failed: 0
- Execution time: 0.022 seconds

### 4.2 Follow-up Execution

After the addition of MANIFEST.in and the
corresponding repository update, the test suite
was executed again.

Recorded result:

- Tests executed: 6
- Tests passed: 6
- Tests failed: 0
- Execution time: 0.035 seconds

Both recorded executions completed successfully.

## 5. Editable Package Installation

The package was installed in editable mode using:

    python -m pip install -e .

The installation completed successfully.

The resulting distribution was identified as:

    unistatlab-0.1.0.dev0

The package was subsequently imported and
its initial metadata and documentation were
checked.

## 6. Distribution Build Verification

Two standard Python distribution formats
were generated:

1. Source Distribution (sdist).
2. Wheel Distribution.

The build command was:

    python -m build --sdist --wheel

Recorded build tools:

- Build frontend: 1.6.1
- Setuptools: 84.2.1

Both distribution artifacts were generated
successfully.

### 6.1 Generated Artifacts

Source Distribution:

    unistatlab-0.1.0.dev0.tar.gz

Wheel:

    unistatlab-0.1.0.dev0-py3-none-any.whl

## 7. Source Distribution Inspection

The Source Distribution archive was inspected
programmatically using Python's tarfile module.

Seven required contents were checked:

1. CITATION.cff
2. LICENSE
3. MANIFEST.in
4. README.md
5. pyproject.toml
6. Python package source.
7. Package test module.

Recorded result:

- Required contents checked: 7
- Checks passed: 7
- Checks failed: 0

The inspection confirmed that CITATION.cff
was included after the addition of MANIFEST.in.

## 8. Wheel Distribution Inspection

The Wheel archive was inspected programmatically
using Python's zipfile module.

Four required content categories were verified:

1. Python package module.
2. Apache license file.
3. Distribution metadata.
4. Wheel metadata.

All four checks passed.

The metadata extracted from the Wheel included:

- Name: unistatlab
- Version: 0.1.0.dev0
- Requires-Python: >=3.11
- License-Expression: Apache-2.0

All four expected metadata values matched.

CITATION.cff was required and verified in the
Source Distribution. It was not a required
component of the Wheel inspection.

## 9. Isolated Distribution Installation Verification

Both distribution formats were installed separately
into independent target directories.

The installation procedures used:

- pip target-directory installation.
- --no-deps.
- Separate installation paths.
- Python execution with global site-packages
  disabled using the -S option.
- Explicit checks of the installed module location.

### 9.1 Wheel Installation

The Wheel was installed into:

    /tmp/unistatlab-wheel-isolated/

Six verification checks passed:

1. Isolated package import.
2. Package version.
3. Package documentation.
4. Apache-2.0 metadata.
5. Python requirement.
6. License file.

Recorded results:

- Checks passed: 6
- Checks failed: 0
- Process return code: 0
- Installed version: 0.1.0.dev0

The imported module was located at:

    /tmp/unistatlab-wheel-isolated/unistatlab/__init__.py

### 9.2 Source Distribution Installation

The Source Distribution was installed into:

    /tmp/unistatlab-sdist-isolated/

Six verification checks passed:

1. Isolated package import.
2. Package version.
3. Package documentation.
4. Apache-2.0 metadata.
5. Python requirement.
6. License file.

Recorded results:

- Checks passed: 6
- Checks failed: 0
- Process return code: 0
- Installed version: 0.1.0.dev0

The imported module was located at:

    /tmp/unistatlab-sdist-isolated/unistatlab/__init__.py

Both distribution installation procedures
completed successfully.

### 9.3 Virtual Environment Attempt

An initial attempt to create a separate Python
virtual environment using venv failed during
the ensurepip stage.

The captured traceback established that
ensurepip returned a non-zero exit status,
but did not establish the underlying root cause.

Therefore, this attempt was not classified
as a successful virtual environment installation.

The subsequent independent target-directory
installation approach was used instead.

Both the Wheel and Source Distribution
passed their respective isolated verification
procedures using that approach.

## 10. Continuous Integration

GitHub Actions was configured to provide
automated package verification.

The workflow is triggered by:

- Push events targeting main.
- Pull requests targeting main.
- Manual workflow dispatch.

The Python matrix includes:

- Python 3.11
- Python 3.12
- Python 3.13
- Python 3.14

The workflow includes:

1. Repository checkout.
2. Python environment setup.
3. Editable package installation.
4. Package foundation tests.
5. Source Distribution building.
6. Wheel building.
7. Distribution content inspection.
8. Wheel metadata verification.
9. Isolated installation of both distribution formats.
10. Package import and metadata verification.

### 10.1 First CI Run

Recorded workflow information:

- Workflow: UniStatLab CI
- Run number: 1
- Commit: 6ce070bf289e72a1665d82af8564292f111eeed9
- Result: Success

This run executed the initial automated
testing and distribution build workflow.

It did not include the later isolated
distribution installation checks.

### 10.2 Second CI Run

Recorded workflow information:

- Workflow: UniStatLab CI
- Run number: 2
- Commit: 179f1a6d93f53d0ff1fda534f3ac8d4d5688af03
- Result: Success
- Python matrix jobs: 4
- Successful matrix jobs: 4

The second workflow included the expanded
distribution verification procedures and
isolated installation checks.

### 10.3 Continuous Integration Conclusion

Both recorded workflow runs completed
successfully.

The second run verified the package foundation,
distribution construction, distribution contents,
metadata, and isolated installation procedures
across the configured Python matrix.

These results apply to the recorded workflow
runs and their respective source revisions.

## 11. Consolidated Verification Results

The following table summarizes the recorded
verification activities.

| Verification activity | Recorded result |
|---|---|
| Python syntax compilation | Passed |
| Editable package installation | Passed |
| Initial package foundation tests | 6/6 |
| Follow-up package foundation tests | 6/6 |
| Source Distribution build | Passed |
| Wheel build | Passed |
| Source Distribution inspection | 7/7 |
| Wheel inspection | 4/4 |
| Isolated Wheel installation | 6/6 |
| Isolated Source Distribution installation | 6/6 |
| First GitHub Actions run | Success |
| Second GitHub Actions run | Success |
| Second CI Python matrix | 4/4 jobs |

The results establish that the current
package foundation has passed the recorded
software testing and distribution procedures.

They do not establish the correctness
of statistical algorithms that have not
yet been implemented.

## 12. Current Scientific Scope and Limitations

The current UniStatLab package contains
the initial Python package foundation.

Principal Component Analysis (PCA) and
Correspondence Analysis (CA/AFC) have not
yet been implemented as functional scientific
software modules.

Consequently, this report does not claim
that the project has established:

- Mathematical correctness of PCA algorithms.
- Mathematical correctness of CA/AFC algorithms.
- Numerical accuracy of statistical procedures.
- Numerical stability of scientific algorithms.
- Scientific validity of experimental findings.
- Performance of implemented statistical methods.
- Independent scientific validation.

These claims require separate mathematical
specifications, implemented algorithms,
reference comparisons, numerical experiments,
and documented test results.

No practical research findings or empirical
scientific conclusions are reported here.

## 13. Reproducibility and Traceability

The source code, package configuration,
test suite, and CI workflow are maintained
in the public repository:

https://github.com/soufyanemouissi/UniStatLab

Relevant source revisions recorded in this
report include:

- e44f756: source distribution manifest update.
- 6ce070bf289e72a1665d82af8564292f111eeed9:
  first CI workflow run.
- 179f1a6d93f53d0ff1fda534f3ac8d4d5688af03:
  second CI workflow run.

Future verification records should additionally
document:

- Exact source revision.
- Python version.
- Build backend and dependency versions.
- Test commands and configurations.
- Dataset provenance and licensing.
- Experimental procedures.
- Measured results.
- Known limitations.

## 14. Verification and Reporting Policy

UniStatLab follows an evidence-based
software verification policy.

No software feature will be described as
tested unless the corresponding test has
actually been executed.

No algorithm will be described as
mathematically validated without documented
mathematical evidence.

No experimental result will be presented
without traceable data and reproducible
procedures.

Synthetic data must be clearly distinguished
from real-world datasets.

All known limitations, unsuccessful tests,
and relevant methodological constraints
must be reported transparently.

## 15. Future Verification and Research Work

The following activities are planned and
have not yet been completed:

- Mathematical specification of statistical methods.
- Implementation of statistical data processing.
- Principal Component Analysis implementation.
- Correspondence Analysis implementation.
- Unit and integration testing of scientific modules.
- Numerical accuracy and stability testing.
- Regression testing.
- Independent reference implementation comparisons.
- Real-world application studies using documented datasets.
- Performance benchmarking.
- Reproducibility studies.
- Scientific documentation and technical reporting.
- Versioned software releases and archival.

Each planned activity will be documented
after its implementation and verification.

## 16. Current Verification Status

The current verification status is limited
to the Python package foundation and its
distribution procedures.

The package has successfully passed the
recorded foundation tests, distribution
builds, archive inspections, isolated
installation checks, and two GitHub Actions
workflow runs.

The scientific algorithm development and
mathematical validation stages remain
future work.

This report will be updated as additional
software components, mathematical methods,
experimental applications, and verification
procedures are implemented and tested.
