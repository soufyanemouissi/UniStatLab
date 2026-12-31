# UniStatLab — Scientific and Software Architecture

**Document status:** Proposed target architecture  
**Project status:** Initial development stage  
**Package name:** unistatlab  
**Current development version:** 0.1.0.dev0

---

## 1. Purpose and Scope

This document defines the proposed scientific and
software architecture of UniStatLab.

It establishes the architectural principles,
software components, dependency boundaries,
mathematical requirements, data management
procedures, numerical computing policies,
testing strategy, and development roadmap.

The architecture is designed to support a modular,
reproducible, extensible, and scientifically
transparent Python-based scientific computing
platform.

This document describes the intended architecture.
Planned components must not be interpreted as
implemented, tested, or scientifically validated
features.

## 2. Project Overview

UniStatLab is an open-source scientific software
project focused on applied mathematics,
statistical computing, and multivariate
data analysis.

Its planned scientific scope includes:

- Statistical data analysis.
- Principal Component Analysis (PCA).
- Correspondence Analysis (CA/AFC).
- Numerical and computational methods.
- Reproducible statistical experiments.
- Scientific visualization and reporting.

The project aims to connect mathematical
foundations, reliable numerical implementation,
practical research applications, and
reproducible scientific outputs.

## 3. Architectural Objectives

The architecture has the following objectives:

1. Mathematical transparency.
2. Numerical reliability.
3. Modular software organization.
4. Reproducibility of computational results.
5. Explicit data validation.
6. Clear separation of responsibilities.
7. Independent testability of scientific methods.
8. Maintainability and extensibility.
9. Transparent documentation of assumptions.
10. Support for practical scientific applications.

## 4. Fundamental Architectural Principles

### 4.1 Separation of Concerns

Data processing, mathematical calculations,
numerical operations, result management,
visualization, and user interfaces must have
distinct responsibilities.

### 4.2 Mathematical Traceability

Every scientific method must have documented:

- Mathematical definitions.
- Assumptions.
- Input requirements.
- Computational procedures.
- Output definitions.
- Numerical conventions.
- Validation criteria.

### 4.3 Reproducibility

A computational experiment should be reproducible
when its data, parameters, source revision,
software environment, and random-number settings
are sufficiently specified.

Exact bitwise equality across different numerical
platforms must not be assumed without verification.

### 4.4 Explicit Data Validation

Invalid dimensions, unsupported data types,
missing observations, non-finite values, and
mathematically undefined cases must be handled
through explicit validation procedures.

### 4.5 Evidence-Based Development

A feature must not be described as implemented,
tested, or validated unless the corresponding
implementation and verification evidence exists.

### 4.6 Controlled Dependencies

The scientific computing core must not depend
on optional graphical interfaces, reporting
frameworks, or presentation components.

Internal dependencies must remain explicit
and acyclic.

## 5. Proposed High-Level Architecture

The target architecture consists of the following
logical components.

### 5.1 Public Interface Layer

This layer defines how external users interact
with UniStatLab.

Potential interfaces include:

- Python programming interfaces.
- Command-line interfaces.
- Optional graphical interfaces.
- Future research and educational applications.

Interfaces must remain separate from
the scientific computing core.

### 5.2 Application and Workflow Layer

This layer coordinates analytical workflows.

Its responsibilities include:

- Analysis configuration.
- Method selection.
- Execution coordination.
- Validation of workflow parameters.
- Result collection.
- Preparation of analytical outputs.

It must not duplicate the mathematical
implementation of scientific methods.

### 5.3 Data Management Layer

This layer manages analytical inputs
and their preparation.

Responsibilities include:

- Data ingestion.
- Data structure validation.
- Variable identification.
- Observation identification.
- Missing-data diagnostics.
- Data transformation.
- Preservation of labels and identifiers.
- Dataset provenance management.

Original input data must remain distinguishable
from transformed analytical data.

### 5.4 Scientific Methods Layer

This layer contains the actual statistical
and mathematical algorithms.

Its planned components include:

- Descriptive statistics.
- Statistical analysis.
- Principal Component Analysis.
- Correspondence Analysis.
- Supporting multivariate procedures.

Each scientific method must have its own
mathematical specification and test suite.

### 5.5 Numerical Computing Layer

This layer provides numerical operations
shared by scientific methods.

Potential responsibilities include:

- Matrix operations.
- Linear algebra.
- Singular Value Decomposition.
- Eigenvalue and eigenvector computations.
- Matrix rank estimation.
- Numerical tolerances.
- Numerical diagnostics.
- Convergence assessment.

Numerical algorithms must be selected
according to mathematical requirements,
numerical stability, and benchmark evidence.

### 5.6 Results and Diagnostics Layer

This layer defines structured representations
of analytical results.

It should preserve:

- Computed numerical quantities.
- Analysis parameters.
- Variable identifiers.
- Observation identifiers.
- Numerical diagnostics.
- Warnings.
- Computational metadata.

Results must remain separate from their
visual presentation.

### 5.7 Reporting and Visualization Layer

This layer transforms structured analytical
results into scientific outputs.

Planned outputs include:

- Statistical tables.
- Numerical summaries.
- Diagnostic visualizations.
- Scree plots.
- Contribution plots.
- Factor maps.
- Scientific reports.
- Reproducibility records.

Presentation components must not change
the underlying numerical results.

### 5.8 Testing and Validation Layer

This layer verifies the software and
its scientific computations.

It includes:

- Unit testing.
- Integration testing.
- Regression testing.
- Mathematical property testing.
- Numerical verification.
- Reference implementation comparisons.
- Distribution testing.
- Reproducibility testing.

## 6. Component Dependencies and Data Flow

The intended workflow is:

1. Data acquisition.
2. Data inspection.
3. Input validation.
4. Data preparation.
5. Analysis configuration.
6. Scientific computation.
7. Numerical diagnostics.
8. Result validation.
9. Interpretation and visualization.
10. Scientific reporting.
11. Reproducibility documentation.

The intended dependency direction is:

    External Interfaces
            |
            v
    Application and Workflow Layer
            |
            v
    Data Validation and Scientific Methods
            |
            v
    Numerical Computing Components
            |
            v
    Structured Analytical Results
            |
            v
    Reporting and Visualization

This diagram describes the conceptual workflow,
not a requirement for every component to import
directly from the component immediately below it.

The following dependency rules apply:

- Interfaces may invoke application workflows.
- Application workflows may invoke scientific methods.
- Scientific methods may use validated data
  structures and numerical components.
- Numerical components must remain independent
  of application-specific reporting.
- Reporting components consume structured results.
- Scientific methods must not depend on
  graphical interfaces.
- Circular dependencies are not permitted.

## 7. Data Contracts and Validation

### 7.1 General Data Requirements

Analytical inputs should preserve:

- Numerical observations or categorical counts.
- Variable names.
- Observation identifiers.
- Original dimensions.
- Data types.
- Missing-data information.
- Source information.
- Dataset licensing information.

### 7.2 Missing Data

Missing observations must have an explicit
and documented treatment policy.

Possible policies include:

- Rejection of incomplete input.
- Complete-case analysis where mathematically
  and scientifically appropriate.
- Explicit imputation procedures.

Missing values must never be silently replaced
or removed.

The selected policy must be recorded
in the analysis configuration.

### 7.3 Numerical Input Validation

Numerical procedures must validate:

- Input dimensions.
- Numeric data types.
- Finite values.
- Matrix shape.
- Relevant parameter constraints.

Unsupported inputs must generate clear,
documented errors.

### 7.4 Data Integrity

The original dataset must be preserved
or reproducibly recoverable.

Preprocessing must be documented, including
transformations that change the statistical
meaning or scale of the observations.

## 8. Statistical Analysis Component

The statistical component will provide
foundational analytical methods.

Planned areas include:

- Descriptive statistics.
- Measures of central tendency.
- Measures of dispersion.
- Covariance.
- Correlation.
- Distribution summaries.
- Statistical diagnostics.
- Data quality assessment.

Each implemented statistic must document
its mathematical definition, estimator convention,
assumptions, supported data types, and
numerical behavior.

## 9. Principal Component Analysis (PCA)

The PCA component will implement
Principal Component Analysis for
multivariate numerical datasets.

### 9.1 Mathematical Foundations

Let:

    X in R^(n x p)

represent a numerical data matrix with:

- n observations.
- p numerical variables.

The implementation must document:

- Data centering.
- Variable scaling.
- Covariance-based PCA.
- Correlation-based PCA.
- Eigenvalues.
- Eigenvectors.
- Singular Value Decomposition.
- Principal component scores.
- Explained variance.
- Individual contributions.
- Variable contributions.
- Squared cosines.

### 9.2 Mathematical Specification

Let the centered matrix be:

    X_c = X - 1_n mu^T

where mu contains the column means.

For standardized PCA, define:

    Z = X_c D_s^(-1)

where D_s contains the selected positive
variable scaling factors.

For covariance-based PCA:

    Z = X_c

The decomposition is:

    Z = U Sigma V^T

The sample covariance eigenvalues are:

    lambda_k = sigma_k^2 / (n - 1)

The principal component scores are:

    T = Z V

The explained variance ratio is:

    rho_k = lambda_k / sum_j lambda_j

The selected preprocessing convention,
including centering, scaling, and the variance
denominator, must be explicitly documented.

### 9.3 Numerical and Input Requirements

The implementation must address:

- At least two observations.
- At least one numerical variable.
- Non-finite observations.
- Missing values.
- Constant variables.
- Zero-variance scaling problems.
- Rank-deficient matrices.
- Numerical conditioning.
- Component selection.
- Eigenvector sign ambiguity.

A constant variable cannot be standardized
by division by its zero standard deviation.

Such cases must be handled explicitly
rather than silently producing invalid values.
If all retained variables have zero variance after
centering, the total variance is zero and explained
variance ratios are undefined. The implementation
must return a clear diagnostic rather than perform
division by zero.

### 9.4 PCA Practical Applications

Potential applications include:

- Environmental measurements.
- Economic indicators.
- Experimental scientific datasets.
- Multivariate survey measurements.
- High-dimensional numerical data.
- Exploratory analysis of correlated variables.

Each practical study must define its research
objective, dataset provenance, preprocessing,
methodological conventions, and limitations.

### 9.5 PCA Expected Outputs

Planned outputs include:

- Eigenvalues.
- Singular values.
- Principal axes.
- Principal component scores.
- Explained variance ratios.
- Individual contributions.
- Variable contributions.
- Squared cosines.
- Diagnostic plots.
- Scree plots.
- Factor maps.

Terms such as loadings and variable coordinates
must be defined precisely according to the
selected PCA convention.

## 10. Correspondence Analysis (CA/AFC)

The Correspondence Analysis component will
implement simple Correspondence Analysis
for contingency tables.

Multiple Correspondence Analysis (MCA)
is a distinct method and is outside the
initial scope unless introduced as
a separately specified future component.

### 10.1 Mathematical Foundations

Let:

    N in R^(I x J)

be a non-negative contingency table.

Its grand total is:

    n = sum_i sum_j N_ij

The correspondence matrix is:

    P = N / n

The row and column mass vectors are:

    r = P 1_J

    c = P^T 1_I

Define:

    D_r = diag(r)

    D_c = diag(c)

The standardized residual matrix is:

    S = D_r^(-1/2)
        (P - r c^T)
        D_c^(-1/2)

The Singular Value Decomposition is:

    S = U Sigma V^T

The principal inertias are:

    lambda_k = sigma_k^2

The total inertia satisfies:

    Total Inertia = sum_k lambda_k

Under the independence model, the expected
frequency in cell (i,j) is:

    E_ij = n r_i c_j

Pearson's chi-square statistic is:

    Chi-square = sum_i sum_j
                 (N_ij - E_ij)^2 / E_ij

For a contingency table with strictly positive
row and column masses, total inertia satisfies:

    Total Inertia = Chi-square / n

The maximum number of non-trivial dimensions
is bounded by:

    min(I - 1, J - 1)

for a table with positive row and column masses.

### 10.2 Profiles and Coordinates

The row profiles are defined by:

    D_r^(-1) P

The column profiles are defined by:

    D_c^(-1) P^T

The standard coordinates are:

    Phi = D_r^(-1/2) U

    Gamma = D_c^(-1/2) V

The principal coordinates are:

    F = Phi Sigma

    G = Gamma Sigma

The implementation must distinguish
standard coordinates from principal coordinates.

Plotting conventions must be documented,
because different coordinate scalings
represent different geometric relationships.

### 10.3 Contributions and Squared Cosines

For a non-zero principal inertia lambda_k,
the row contribution to axis k is:

    ctr_ik = r_i F_ik^2 / lambda_k

The column contribution to axis k is:

    ctc_jk = c_j G_jk^2 / lambda_k

Squared cosines must be computed from
the corresponding point coordinates and
their chi-square distances from the origin.

The precise formulas and output conventions
must be included in the mathematical
method specification.

### 10.4 Input Requirements

The input contingency table must contain:

- Finite values.
- Non-negative frequencies.
- At least one row and one column.
- A strictly positive grand total.

Zero-mass rows or columns cannot be directly
used with inverse square-root mass matrices.

Their treatment must be explicitly defined,
such as rejection or documented preprocessing.

No row or column may be silently removed.

The treatment of structural zeros must also
be distinguished from ordinary observed zeros.

### 10.5 Practical CA Applications

Potential applications include:

- Questionnaire response analysis.
- Categorical survey data.
- Social science research.
- Consumer preference studies.
- Associations between categorical variables.
- Classification of categorical profiles.

Interpretation must follow the chi-square
geometry of Correspondence Analysis.

Associations must not automatically be
interpreted as causal relationships.

### 10.6 CA Expected Outputs

Planned outputs include:

- Row masses.
- Column masses.
- Row profiles.
- Column profiles.
- Chi-square distances.
- Standard coordinates.
- Principal coordinates.
- Singular values.
- Principal inertias.
- Total inertia.
- Contributions.
- Squared cosines.
- Factor maps.

## 11. Numerical Computing and Reliability

Numerical reliability is a fundamental
requirement of UniStatLab.

Each numerical procedure must be evaluated
according to its mathematical properties
and computational behavior.

Planned verification areas include:

- Floating-point precision.
- Numerical conditioning.
- Matrix rank.
- Singular values.
- Eigenvalue accuracy.
- Orthogonality.
- Reconstruction errors.
- Numerical tolerances.
- Stability under perturbations.
- Degenerate input cases.

A documented numerical tolerance policy
must distinguish absolute and relative
tolerances where appropriate.

Small numerical residuals must not automatically
be interpreted as mathematical errors,
but large or unexplained residuals must
be investigated.

The numerical backend and algorithm-selection
strategy will be determined through
implementation and benchmarking.

## 12. Practical Research Applications

Practical applications are a required part
of the scientific development of UniStatLab.

Each developed scientific method should
eventually include documented applications.

Every application should report:

1. Research problem.
2. Analytical objective.
3. Dataset source.
4. Dataset provenance.
5. Dataset license and usage rights.
6. Data preparation.
7. Mathematical methodology.
8. Python implementation.
9. Experimental configuration.
10. Measured results.
11. Statistical interpretation.
12. Reference comparison where appropriate.
13. Limitations.
14. Scientific conclusions.

### 12.1 Synthetic Data

Synthetic datasets may be used for
controlled numerical and mathematical tests.

Their synthetic nature must always
be explicitly identified.

They must not be presented as real
experimental observations.

### 12.2 Real-World Data

Real datasets must have traceable
provenance and appropriate usage rights.

Relevant information should include:

- Original source.
- Dataset version.
- License.
- Relevant acquisition details.
- Preprocessing procedures.

Sensitive or restricted data must not
be published without proper authorization.

### 12.3 Scientific Interpretation

Interpretations must distinguish
between numerical observations,
statistical associations, and causal claims.

Conclusions must remain within the limits
of the dataset and analytical method.

## 13. Results and Scientific Reporting

Analytical outputs must be represented
in structured and documented result objects.

A scientific report should distinguish:

- Research objectives.
- Input data.
- Mathematical methodology.
- Computational procedure.
- Observed numerical results.
- Statistical interpretation.
- Practical implications.
- Limitations.
- Conclusions.

Every result should retain sufficient
metadata to identify its originating
analysis and computational configuration.

Reporting components must not modify
the original analytical results.

## 14. Reproducibility and Traceability

Reproducibility must be considered
throughout the entire analytical workflow.

Relevant records should include:

- Git source revision.
- Package version.
- Python version.
- Dependency versions.
- Numerical backend.
- Dataset identifier.
- Dataset provenance.
- Data preprocessing.
- Analysis parameters.
- Random seed where applicable.
- Execution configuration.
- Numerical tolerances.
- Output records.

Where exact numerical equality is not
guaranteed across platforms, comparisons
must use documented tolerances and
appropriate mathematical criteria.

## 15. Testing and Scientific Validation

Testing must cover software behavior
and mathematical properties separately.

### 15.1 Package Tests

Verify:

- Package installation.
- Package import.
- Package metadata.
- Distribution contents.
- Licensing metadata.
- Supported Python environments.

### 15.2 Unit Tests

Test individual functions, data structures,
validation procedures, and numerical operations.

### 15.3 Integration Tests

Verify interactions between data processing,
scientific methods, numerical components,
and analytical result objects.

### 15.4 Mathematical Property Tests

For PCA, appropriate properties include:

- Centered data have zero column means
  within the declared numerical tolerance.
- Principal axes satisfy the required
  orthogonality conditions.
- Singular values are non-negative.
- Eigenvalues are non-negative up to
  acceptable numerical error.
- Explained variance calculations
  agree with the selected convention.
- Reconstruction errors are consistent
  with the retained component dimensions.

For CA, appropriate properties include:

- Row masses sum to one.
- Column masses sum to one.
- Valid row profiles sum to one.
- Valid column profiles sum to one.
- Principal inertias correspond to
  squared singular values.
- Total inertia agrees with the
  chi-square statistic divided by n.
- Contributions satisfy their
  corresponding normalization properties
  for non-zero axes.

### 15.5 Numerical Tests

Test:

- Nearly singular matrices.
- Rank-deficient data.
- Extreme numerical scales.
- Constant variables.
- Small and large valid datasets.
- Empty or invalid input.
- Numerical stability under perturbations.

### 15.6 Regression Tests

Ensure that previously verified
software behavior remains stable
after modifications.

### 15.7 Reference Comparisons

Compare selected results against
independent reference calculations
or established scientific software.

Before interpreting differences,
the mathematical conventions must
be aligned.

For PCA, this includes centering,
scaling, covariance conventions,
and component selection.

For CA, this includes masses,
coordinate scaling, inertia,
and the treatment of zero masses.

Eigenvector sign ambiguity and
non-unique bases for repeated eigenvalues
must be considered in comparisons.

### 15.8 Performance Benchmarks

Performance studies must document:

- Hardware.
- Operating environment.
- Python version.
- Dependency versions.
- Dataset dimensions.
- Algorithm configuration.
- Measurement procedure.
- Repeated measurements.
- Observed performance.

Performance claims must be based
on measured benchmarks.

## 16. Reporting, Visualization, and Interpretation

Visualization should communicate
the mathematical results accurately.

Planned visualization components include:

- Scree plots.
- Explained variance plots.
- Variable maps.
- Individual maps.
- Contribution plots.
- Squared cosine plots.
- Correspondence maps.
- Numerical diagnostic plots.

Each plot must state the relevant
dimensions, coordinate conventions,
and interpretation limitations.

Visual proximity must not be treated
as proof of causality or statistical
significance.

## 17. Public API and User Interaction

The public Python API should be:

- Explicit.
- Consistent.
- Documented.
- Predictable.
- Testable.
- Versioned.

Public methods should have clearly
defined inputs, parameters, outputs,
exceptions, and numerical conventions.

Internal implementation details should
not be exposed unnecessarily.

Changes to public API behavior must
undergo appropriate testing and
compatibility review.

## 18. Proposed Python Package Structure

The following structure represents
a proposed future organization.

It is not a description of files
that currently exist.

    src/
      unistatlab/
        __init__.py

        core/
          exceptions.py
          results.py

        data/
          validation.py
          structures.py

        statistics/
          descriptive.py

        multivariate/
          pca.py
          correspondence.py

        numerical/
          linalg.py

        reporting/
          tables.py
          plots.py

The exact module boundaries and names
will be finalized as implementation
requirements become clearer.

Directories must be introduced only
when they serve an actual software
responsibility.

The initial architecture should avoid
unnecessary abstractions and premature
complexity.

## 19. Testing Package Structure

The existing package foundation test
will be expanded as scientific modules
are implemented.

Potential test modules include:

    tests/
      test_package.py
      test_data_validation.py
      test_statistics.py
      test_pca.py
      test_correspondence.py
      test_numerical.py
      test_integration.py
      test_regression.py

Test fixtures and reference datasets
must be organized and documented
according to their purpose and license.

Test discovery configuration must
be updated whenever the test layout
changes.

## 20. Dependencies and Numerical Backend

Runtime dependencies must be selected
according to actual implementation needs.

The project must not introduce
unnecessary third-party packages.

Potential numerical and data-processing
dependencies may include:

- NumPy.
- SciPy.
- Pandas.

Potential visualization dependencies
may be treated as optional components.

The final dependency selection must
consider:

- Mathematical requirements.
- Numerical stability.
- Supported Python versions.
- Installation compatibility.
- Maintenance.
- Licensing.
- Reproducibility.
- Performance benchmarks.

The current absence of scientific
runtime dependencies is intentional
until the corresponding requirements
are established.

## 21. Internationalisation

The planned user-facing languages are:

- English.
- French.
- Arabic.

Mathematical definitions, API identifiers,
and numerical outputs must remain
consistent across language presentations.

Localized documentation and explanations
must preserve the original scientific
meaning.

Language support should not introduce
different mathematical behavior.

## 22. Licensing, Citation, and Archival

UniStatLab is distributed under
the Apache License, Version 2.0.

The project maintains citation metadata
through CITATION.cff.

The author's ORCID is included
in the citation metadata.

Future stable releases are intended
to be archived through an appropriate
research repository, such as Figshare.

A persistent DOI should be associated
with the archived release after its
actual publication.

No DOI or publication record may
be reported before it has been issued.

## 23. Scientific Software Publication

A future scientific software manuscript
may describe:

- Scientific motivation.
- Architectural design.
- Mathematical foundations.
- Implemented methods.
- Numerical algorithms.
- Software verification.
- Practical applications.
- Benchmark experiments.
- Reproducibility.
- Known limitations.

The manuscript must describe only
functionality that has been implemented
and supported by verifiable evidence.

Journal submission and journal acceptance
must be reported as separate events.

## 24. Security and Data Governance

The project should maintain appropriate
software and data governance practices.

These include:

- Dependency monitoring.
- Input validation.
- Safe file handling.
- Dataset licensing checks.
- Data provenance documentation.
- Protection of sensitive information.
- Transparent treatment of user data.

Public examples must not contain
unauthorized private or restricted data.

## 25. Implementation Roadmap

Development will proceed through
controlled and evidence-based stages.

### Stage 1. Package Foundation

- Establish repository structure.
- Configure Python packaging.
- Establish package foundation tests.
- Implement automated CI.
- Document package verification.

### Stage 2. Scientific Architecture

- Define shared data structures.
- Define validation contracts.
- Specify scientific method interfaces.
- Establish numerical conventions.
- Document dependency boundaries.

### Stage 3. Data Processing

- Implement data validation.
- Implement input preparation.
- Define missing-data policies.
- Preserve dataset identifiers.
- Document preprocessing.

### Stage 4. Statistical Foundations

- Implement descriptive statistics.
- Implement covariance and correlation.
- Establish mathematical reference tests.

### Stage 5. Principal Component Analysis

- Finalize mathematical specifications.
- Implement PCA procedures.
- Verify mathematical properties.
- Test numerical stability.
- Compare reference implementations.
- Develop practical applications.

### Stage 6. Correspondence Analysis

- Finalize mathematical specifications.
- Implement CA/AFC procedures.
- Verify chi-square geometry.
- Test numerical properties.
- Compare reference implementations.
- Develop practical applications.

### Stage 7. Advanced Verification

- Expand unit tests.
- Expand integration tests.
- Implement regression tests.
- Conduct numerical verification.
- Conduct benchmark experiments.
- Improve reproducibility procedures.

### Stage 8. Documentation and Applications

- Complete technical documentation.
- Develop scientific examples.
- Prepare practical application reports.
- Expand multilingual documentation.
- Document limitations.

### Stage 9. Stable Releases and Research Dissemination

- Prepare verified software releases.
- Archive stable versions.
- Obtain persistent identifiers.
- Maintain citation metadata.
- Prepare a scientific software manuscript.

Progression between stages must
be based on documented implementation,
testing, and verification evidence.

## 26. Current Implementation Status

At the time of writing, UniStatLab
has established its initial Python
package foundation.

The existing implementation includes:

- Initial Python package structure.
- Python packaging configuration.
- Apache-2.0 licensing.
- Citation metadata.
- Initial package foundation tests.
- Distribution build procedures.
- Distribution inspection procedures.
- Isolated distribution installation checks.
- GitHub Actions continuous integration.
- Software testing documentation.

The scientific algorithms and advanced
analytical components described in this
document remain planned work.

They must not be represented as implemented
or scientifically validated until their
development and verification are complete.

## 27. Architectural Governance

Architectural decisions must be
documented and justified.

Changes affecting:

- Mathematical definitions.
- Numerical behavior.
- Data contracts.
- Public APIs.
- Package compatibility.
- Reproducibility.

must undergo appropriate review
and testing.

The architecture may evolve as the
software develops, but mathematical
transparency, numerical reliability,
modularity, and reproducibility must
remain central requirements.

## 28. Final Architectural Principle

UniStatLab aims to establish a scientific
computing platform in which mathematical
foundations, software implementation,
numerical verification, practical
applications, and reproducible reporting
form a coherent development process.

Scientific credibility must be supported
by transparent methodologies, verified
implementations, reproducible experiments,
and explicit acknowledgement of limitations.
