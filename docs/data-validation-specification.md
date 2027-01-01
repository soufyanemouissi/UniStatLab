
# UniStatLab — Data Validation Specification

**Document status:** Implemented specification; verification evidence recorded  
**Specification version:** 0.1.0  
**Package version:** 0.1.0.dev0  
**Target module:** `unistatlab.data.validation`  
**Target file:** `src/unistatlab/data/validation.py`  
**Minimum Python version:** 3.11  
**Verified Python versions:** 3.11, 3.12, 3.13, and 3.14  
**Runtime dependencies:** Python standard library only  
**Implementation status:** Implemented; automated CI verification passed

---

## 1. Purpose

This document specifies the mathematical input contract,
software behaviour, implementation requirements, and
verification criteria of the initial numerical data
validation component of UniStatLab.

The component establishes an explicit validation boundary
for numerical tabular inputs before they are passed to
statistical or mathematical procedures.

Its primary responsibilities are to:

- Validate input container structure.
- Validate matrix dimensions.
- Validate supported numerical scalar types.
- Detect missing values.
- Detect non-finite floating-point values.
- Produce clear and deterministic validation errors.
- Preserve the original input without implicit conversion
  or modification.

The component provides a general numerical matrix
validation procedure. It does not determine whether
a dataset is scientifically suitable for a particular
statistical method.

The implementation has been integrated into the
UniStatLab Python package.

Its unit tests and automated distribution verification
procedures have passed through the repository's
GitHub Actions continuous integration workflow.

These results document software verification of the
implemented functionality. They do not establish
the absence of all possible defects or the scientific
validity of statistical methods that have not yet
been implemented.

## 2. Architectural Context

The component belongs to the Data Management Layer
described in `docs/architecture.md`.

It supports the architectural requirements for:

- Explicit input validation.
- Data integrity.
- Separation of responsibilities.
- Predictable error handling.
- Reproducible software behaviour.
- Independent testing of data-processing components.

The component must remain independent of:

- Principal Component Analysis.
- Correspondence Analysis.
- Statistical estimation procedures.
- Numerical decomposition algorithms.
- Visualization frameworks.
- Graphical user interfaces.

Method-specific input requirements must be implemented
within their respective scientific components.

This specification covers the initial low-level
numerical matrix validation function.

It does not complete every responsibility of the
Data Management Layer.

Dataset identifiers, variable metadata, observation
metadata, provenance information, licensing metadata,
and input preparation require separate specifications
or components.

The initial implementation uses only the Python
standard library. No third-party runtime dependency
is required for this functionality.

## 3. Scope

### 3.1 Implemented Functionality

The initial validator supports:

- Two-dimensional numerical tables.
- Non-empty observation dimensions.
- Non-empty variable dimensions.
- Rectangular row structures.
- Python built-in integer values.
- Python built-in floating-point values.
- Missing-value detection.
- Non-finite floating-point detection.
- Explicit structural and numerical errors.
- Preservation of the original input.

### 3.2 Excluded Functionality

The following capabilities are outside the scope
of the initial implementation:

- NumPy array adapters.
- pandas DataFrame adapters.
- Categorical data validation.
- Contingency-table-specific validation.
- Variable-name management.
- Observation-identifier management.
- Dataset provenance management.
- Dataset licensing metadata structures.
- Missing-value imputation.
- Automatic deletion of observations.
- Automatic deletion of variables.
- Data normalization and standardization.
- Statistical estimation.
- PCA-specific validation.
- CA-specific validation.

These exclusions do not remove the capabilities
from the long-term UniStatLab architecture.

They must be specified separately before their
implementation.

## 4. Input Data Contract

### 4.1 Mathematical Representation

The input represents a two-dimensional numerical table:

    X in R^(n x p)

where:

- n represents the number of observations.
- p represents the number of variables.

The general validator requires:

    n >= 1

    p >= 1

Therefore, the input must contain at least
one observation and one variable.

A single-observation matrix is permitted.

Individual statistical methods may impose
stricter dimensional requirements.

### 4.2 Supported Containers

The implementation accepts only the following
built-in Python containers:

- `list`
- `tuple`

Both the outer table and every individual row
must be an exact built-in `list` or `tuple`.

Container subclasses are not supported.

The following containers are not accepted
as table or row containers:

- Strings.
- Bytes.
- Byte arrays.
- Dictionaries.
- Sets.
- Generators.
- Arbitrary iterators.
- NumPy arrays.
- pandas DataFrames.
- Unsupported custom containers.

NumPy and pandas support require separately
specified adapters.

This restriction establishes an explicit,
dependency-free initial input contract.

### 4.3 Rectangular Structure

Every row must contain exactly the same number
of elements.

The following conditions are rejected:

- An empty outer table.
- A row containing zero elements.
- A row that is not an accepted built-in container.
- Rows with inconsistent lengths.

The validator must never:

- Truncate rows.
- Pad rows.
- Reshape the input.
- Remove irregular observations.
- Remove irregular variables.

Structural problems must generate explicit errors.

## 5. Numerical Value Requirements

### 5.1 Accepted Numerical Types

The implementation explicitly accepts:

- Built-in Python integers (`int`).
- Built-in Python floating-point values (`float`).

Only exact built-in scalar types are supported.

Boolean values and numerical subclasses
are not accepted.

### 5.2 Rejected Values

The validator rejects:

- Boolean values.
- Numeric strings.
- Arbitrary text.
- Complex numbers.
- Unsupported numerical classes.
- Decimal values.
- Fraction values.
- Third-party numerical scalar types.
- Other unsupported objects.

No implicit conversion of strings or unsupported
objects into numerical values is permitted.

In particular, Boolean values must not be accepted
as integers, despite Python's type hierarchy.

### 5.3 Negative and Zero Values

Negative and zero values are permitted
by the general numerical validator.

The following examples are valid numerical values:

    -5
    0
    0.0
    -0.0
    3.75

Restrictions such as non-negative contingency
frequencies belong to the Correspondence Analysis
input contract, not to general numerical validation.

Constant variables and zero-variance matrices
are not rejected solely by the general validator.

Their treatment belongs to the relevant
statistical method.

### 5.4 Large Integer Values

Python integers support arbitrary-precision
integer representation.

A valid integer must not be rejected simply
because its magnitude exceeds the range of
floating-point representation.

The general validator must not convert integers
to floating-point values.

Any downstream numerical method that requires
finite-precision representation must separately
validate conversion safety, numerical range,
and potential precision loss.

## 6. Missing and Non-Finite Values

### 6.1 Missing Values

The initial validator recognizes and rejects:

- `None`.
- IEEE floating-point NaN.

Missing values produce a dedicated
`MissingDataError`.

### 6.2 Non-Finite Values

Positive and negative floating-point infinity
are rejected.

The validator recognizes:

- Positive infinity.
- Negative infinity.

These values produce a dedicated
`NonFiniteValueError`.

NaN is classified as missing data,
not as an ordinary infinity error.

### 6.3 Missing-Data Policy

The initial validator uses a strict policy.

Incomplete numerical matrices are rejected.

The validator must never silently:

- Replace missing values.
- Convert missing values into zero.
- Delete observations.
- Delete variables.
- Perform imputation.
- Perform complete-case analysis.

Future missing-data procedures must have
separate mathematical and software specifications.

## 7. Data Integrity

Validation must not modify the original input.

The validator must not:

- Modify values in place.
- Reorder observations.
- Reorder variables.
- Change the original containers.
- Coerce numerical types.
- Perform normalization.
- Perform standardization.
- Create an undocumented transformed dataset.

The validation operation is a verification step,
not a preprocessing operation.

The function validates the input as observed
during its execution.

It does not provide an immutable snapshot
or guarantee that the input will remain unchanged
after validation.

The caller must not modify the input while it is
being validated or between validation and its
subsequent analytical use.

## 8. Public Function and API Contract

The implemented public function is:

    validate_numeric_matrix(data: object) -> tuple[int, int]

Implemented module:

    unistatlab.data.validation

### 8.1 Successful Validation

If validation succeeds, the function returns:

    (n_observations, n_variables)

For example:

    [[1, 2], [3, 4], [5, 6]]

returns:

    (3, 2)

The returned tuple describes the validated
matrix dimensions.

The function does not return a converted matrix,
a modified copy, or a transformed dataset.

### 8.2 Failed Validation

Invalid input raises a documented validation
exception.

The implemented exception hierarchy is:

    DataValidationError(ValueError)
        |
        |-- DataShapeError
        |-- DataTypeError
        |-- MissingDataError
        |-- NonFiniteValueError

All specialized exceptions inherit
from `DataValidationError`.

The public exception classes and validation
function are defined in:

    unistatlab.data.validation

They are available directly from that module.

Top-level package re-exports are not part
of the initial API contract.

### 8.3 Error Information

Error messages identify the nature
and location of the problem.

Cell positions use zero-based indexing.

Examples:

    Missing value at row 2, column 1.

    Non-finite value at row 0, column 3.

    Unsupported numerical type at row 1, column 2.

    Row 2 has 2 columns; expected 3.

Error messages must not disclose actual cell
contents unnecessarily.

### 8.4 Deterministic Error Ordering

Validation follows a deterministic sequence.

The required order is:

1. Validate the outer container type.
2. Check that the outer table is non-empty.
3. Validate every row container.
4. Check that every row is non-empty.
5. Check that all rows have identical lengths.
6. Validate cell values in row-major order.

All structural checks are completed
before numerical cell validation begins.

The first detected structural error is reported
before any cell-level error.

During cell validation, the first invalid cell
in row-major order is reported.

This rule establishes deterministic error selection.

Aggregated data-quality reports are outside
the initial function's scope.

## 9. Method-Specific Validation Boundaries

General matrix validation must not impose
conditions that belong to individual methods.

### 9.1 Principal Component Analysis

PCA may require:

- At least two observations.
- At least one numerical variable.
- A documented centering convention.
- A documented scaling convention.
- Explicit treatment of constant variables.
- Explicit treatment of zero-variance matrices.
- Valid explained variance calculations.

The general numerical matrix validator may accept
a single-observation matrix.

The PCA component must enforce its own
stricter requirements.

In particular, constant variables cannot be
standardized through division by zero.

Explained variance ratios must not be calculated
when the total variance is zero.

### 9.2 Correspondence Analysis

Correspondence Analysis requires
a separate contingency-table validation contract.

That contract must address:

- Non-negative frequencies.
- A strictly positive grand total.
- Finite cell values.
- At least one row and one column.
- Positive row and column masses.
- Treatment of zero-mass rows and columns.
- Treatment of structural zeros.

A general numerical validator must not claim
that an arbitrary numerical matrix is suitable
for Correspondence Analysis.

### 9.3 Separation of Responsibilities

The general validator verifies numerical
structure and numerical input values.

It does not establish that a dataset is
scientifically appropriate for any specific
statistical method.

Method-specific validation must remain
within the corresponding scientific component.

## 10. Complexity and Implementation Constraints

The implementation:

- Uses the Python standard library only.
- Avoids unnecessary data copies.
- Avoids global mutable state.
- Produces deterministic results.
- Keeps validation logic independent of presentation.
- Is compatible with Python >= 3.11.
- Uses explicit and readable type checks.

Expected computational complexity:

- Time complexity: O(n p).
- Additional working memory: O(1), excluding
  the input and any generated exception object.

The implementation does not introduce
a numerical backend solely for basic validation.

Floating-point finiteness checks are applied
to accepted floating-point values.

Arbitrary-precision integers are not converted
to floating-point values during validation.

## 11. Testing Specification and Implemented Coverage

The dedicated unit test module is:

    tests/test_data_validation.py

The test suite is executed through:

    python -m unittest discover -s tests -v

The existing tests cover the following categories.

### 11.1 Valid Inputs

Tests include:

- A valid 1 x 1 matrix.
- A valid single-observation matrix.
- A valid multiple-observation matrix.
- A valid matrix containing multiple variables.
- An outer list containing list rows.
- An outer tuple containing tuple rows.
- Valid mixed list and tuple row containers.
- Positive numerical values.
- Negative numerical values.
- Zero values.
- Negative zero.
- Finite floating-point values.
- Very large integer values.

### 11.2 Structural Errors

Tests include:

- Empty outer lists.
- Empty outer tuples.
- Empty rows.
- Invalid outer container types.
- Invalid row container types.
- Container subclasses.
- Inconsistent row lengths.
- One-dimensional inputs.
- Strings supplied as tables.
- Bytes and byte arrays.
- Dictionaries.
- Sets.
- Generators and iterators.

### 11.3 Numerical Type Errors

Tests include:

- Numeric strings.
- Arbitrary strings.
- Boolean values.
- Complex numbers.
- Decimal values.
- Fraction values.
- Unsupported objects.
- Mixed valid and invalid numerical entries.
- Integer and floating-point subclasses.

### 11.4 Missing-Value Errors

Tests include:

- `None`.
- Floating-point NaN.

Each must raise `MissingDataError`.

### 11.5 Non-Finite Errors

Tests include:

- Positive floating-point infinity.
- Negative floating-point infinity.

Each must raise `NonFiniteValueError`.

### 11.6 Data Integrity Tests

Tests verify that:

- Original values remain unchanged.
- Original row ordering remains unchanged.
- Original column ordering remains unchanged.
- Original container identities remain unchanged.
- Original scalar types remain unchanged.
- Returned dimensions match the actual input dimensions.

### 11.7 Deterministic Error Tests

Tests verify:

- Correct exception classes.
- Correct row positions.
- Correct column positions.
- Structural error precedence.
- Row-container validation precedence.
- Empty-row validation precedence.
- Row-major cell error ordering.
- Deterministic first-error selection.

These tests verify selected error categories
and location reporting. They do not constitute
exhaustive verification of every possible
Python object or runtime mutation scenario.

### 11.8 Boundary Cases and Regression-Test Status

The current unit test suite covers selected boundary and error-ordering cases, including:

- Minimum valid dimensions, through single-cell and single-observation matrices.
- Very large Python integer values.
- Negative and zero floating-point values.
- Dedicated acceptance tests for zero and negative integers.
- Positive and negative infinity rejection, including error-location checks.
- Multiple invalid cell values, with deterministic first-error selection.
- Structural error precedence.

The dedicated integer boundary tests confirm that zero and negative built-in integers are accepted under the general numerical input contract.

No defect-specific regression test is currently recorded. The deterministic error-ordering tests verify repeatable error selection; they do not demonstrate protection against recurrence of a previously fixed defect. When a specific defect is identified and fixed, a regression test reproducing that defect should be added and retained.

### 11.9 Distribution Verification Tests

The CI workflow additionally verifies:

- Required files in the Source Distribution.
- Required files in the Wheel.
- Distribution metadata.
- Package version information.
- Python version requirements.
- Apache-2.0 license metadata.
- Presence of the data validation module.
- Isolated installation of both distribution formats.
- Import of `unistatlab.data.validation`
  from the isolated installation target.
- Execution of representative validation cases
  after installation.

These distribution checks complement the unit tests.
They do not replace the full unit test suite.

## 12. Software Verification

Unit tests alone cannot establish
the scientific validity of future analytical methods.

Verification of this component includes:

- Contract-based testing.
- Structural validation testing.
- Numerical input testing.
- Boundary-condition testing.
- Data-integrity testing.
- Deterministic error testing.
- Regression testing.
- Distribution inspection.
- Isolated installation testing.
- Integration of the verification procedures
  into GitHub Actions.

The implementation has been tested through
the repository's automated CI workflow.

The CI matrix covers:

- Python 3.11.
- Python 3.12.
- Python 3.13.
- Python 3.14.

All four configured matrix jobs completed
successfully in the recorded verification runs
for the implementation and subsequent
distribution-verification improvements.

Test coverage measurements and successful CI runs
provide evidence of the tested behaviour.

They must not be treated as mathematical proof
of complete correctness or as evidence that
all possible defects have been eliminated.

Scientific methods introduced in future stages
require their own mathematical specifications,
reference calculations, numerical property tests,
and scientific verification procedures.

## 13. Acceptance Criteria

The initial implementation is considered to have
passed its current automated software acceptance
checks when the following conditions are satisfied:

1. The specified validation function is implemented.

2. The documented exception hierarchy is implemented.

3. Valid inputs return the correct dimensions.

4. Invalid containers produce documented errors.

5. Invalid numerical values produce documented errors.

6. Missing and non-finite values are classified correctly.

7. Error selection follows the specified ordering.

8. The original input remains unchanged.

9. No undocumented conversion or imputation occurs.

10. The public function and exceptions are documented.

11. The unit test suite passes on the active CI matrix.

12. Source Distribution and Wheel contents are checked.

13. Both distribution formats can be installed
    in isolated target directories.

14. The installed validation module can be imported
    from the isolated installation target.

15. Representative validation cases execute successfully
    against the installed distributions.

16. GitHub Actions reports successful completion
    for the relevant implementation and CI commits.

17. The implementation, tests, and documentation
    are reviewed together.

The current implementation has passed the
automated acceptance checks recorded in the
repository's CI workflow.

This acceptance status refers to the specified
software behaviour and verification procedures.

It does not establish formal verification,
independent scientific validation, or the
absence of all possible defects.

## 14. Traceability to Project Architecture

This specification supports the following
sections of `docs/architecture.md`:

- Section 4.4: Explicit Data Validation.
- Section 5.3: Data Management Layer.
- Section 5.8: Testing and Validation Layer.
- Section 7.2: Missing Data.
- Section 7.3: Numerical Input Validation.
- Section 7.4: Data Integrity.
- Section 15.2: Unit Tests.
- Section 15.3: Integration Tests.
- Section 25, Stage 3: Data Processing.

The specification addresses the general numerical
matrix validation responsibility.

It does not claim to complete all responsibilities
of the Data Management Layer or all activities
listed in Stage 3 of the architectural roadmap.

## 15. Implementation and Verification Record

### 15.1 Implemented Files

The initial Data Validation implementation
is maintained in the following files:

    src/unistatlab/data/__init__.py

    src/unistatlab/data/validation.py

    tests/test_data_validation.py

    .github/workflows/ci.yml

The implementation provides:

- The `validate_numeric_matrix` function.
- `DataValidationError`.
- `DataShapeError`.
- `DataTypeError`.
- `MissingDataError`.
- `NonFiniteValueError`.

### 15.2 Implemented Behaviour

The implemented validator:

- Accepts exact built-in lists and tuples
  as table and row containers.
- Accepts exact built-in Python integers
  and finite floating-point values.
- Rejects unsupported container types.
- Rejects unsupported numerical scalar types.
- Rejects Boolean values.
- Rejects missing values represented by
  `None` or floating-point NaN.
- Rejects positive and negative floating-point infinity.
- Rejects empty and irregular matrix structures.
- Reports structural and cell-level errors explicitly.
- Uses zero-based row and column positions.
- Applies deterministic error ordering.
- Returns the observation and variable dimensions.
- Does not modify or implicitly convert the input.

### 15.3 Recorded Implementation and CI Revisions

The following repository revisions record
the implementation and its verification improvements.

**Initial Data Validation implementation:**

- Pull Request: #1.
- Merge commit: `1f4d971`.
- Implementation file: `src/unistatlab/data/validation.py`.
- Unit test file: `tests/test_data_validation.py`.
- Result: GitHub Actions checks completed successfully.

**Distribution verification improvement:**

- Pull Request: #2.
- Merge commit: `6740c91`.
- Updated file: `.github/workflows/ci.yml`.
- Result: GitHub Actions checks completed successfully.

### 15.4 Recorded CI Evidence

The repository's `UniStatLab CI` workflow
runs automated verification against the
configured Python version matrix.

The recorded workflow results include:

| CI run | Source revision | Context | Result |
|---|---|---|---|
| #9 | Pull Request #1 | Initial Data Validation implementation | Success |
| #10 | `1f4d971` | Post-merge verification on `main` | Success |
| #11 | Pull Request #2 | Expanded distribution verification | Success |
| #12 | `6740c91` | Post-merge verification on `main` | Success |
| #16 | `ae27c31` | Documentation-related push to `main` | Success |

CI run #16 completed successfully on `main`.
It is a later documentation-related run and does not
replace the historical implementation verification record.

Its configured Python matrix comprised:

- Python 3.11.
- Python 3.12.
- Python 3.13.
- Python 3.14.

All four configured matrix jobs completed
successfully.

The updated workflow performs:

1. Unit test execution.
2. Source Distribution construction.
3. Wheel construction.
4. Source Distribution content inspection.
5. Wheel content inspection.
6. Distribution metadata verification.
7. Isolated Wheel installation.
8. Isolated Source Distribution installation.
9. Package and data validation module import.
10. Verification of isolated module paths.
11. Verification of installed package files.
12. Representative numerical validation checks.

The workflow verifies successful handling
of representative cases, including valid numerical
input, missing values, and positive and negative
infinity.

These recorded results establish that the specified
automated software checks passed for the source
revisions identified above.

They must not be interpreted as proof of
complete software correctness or scientific
validation of future statistical algorithms.

### 15.5 Current Limitations

The current component does not provide:

- NumPy or pandas input adapters.
- Categorical data structures.
- Dataset metadata management.
- Observation and variable identifiers.
- Provenance or licensing metadata management.
- Missing-value imputation.
- Automatic preprocessing.
- PCA or CA method-specific validation.
- Immutable snapshots of input data.
- Protection against concurrent modification
  of the input by external code.

The caller remains responsible for avoiding
modifications to the input during validation
and before subsequent analytical use.

The component has undergone automated
software verification. Further integration
testing with future shared data structures
and scientific methods remains necessary.

No claim is made that the validation component
has undergone independent external scientific
certification.

## 16. Citation and Release Status

The project maintains its software citation
metadata in the root-level `CITATION.cff` file.

That file records:

- The software title.
- The software type.
- Author metadata.
- The author's ORCID.
- The project license.
- The repository URL.
- Relevant scientific keywords.

The citation metadata is the authoritative
location for the project's author identification
and citation information.

The current development package version is:

    0.1.0.dev0

No release-specific DOI is claimed for
this development version.

A persistent DOI is intended to be associated
with a stable archived software release
when that release is ready for public distribution.

Any DOI must be recorded only after it has
actually been issued by the selected archival
repository.

The package version, source revision, citation
metadata, and archived release must remain
consistent and traceable.

## 17. Implementation Status and Future Work

The initial numerical data validation component
has been implemented and incorporated into
the main UniStatLab repository.

Its current automated unit test and distribution
verification procedures have passed through
GitHub Actions on Python 3.11, 3.12, 3.13,
and 3.14, for the source revisions recorded above.

A subsequent local verification on revision `9ffa9ad`
added dedicated tests for zero and negative built-in
integers and strengthened the negative-infinity error
location assertion. The complete local suite passed
with 37 tests on Python 3.13. This revision has not yet
been verified by GitHub Actions.

The following capabilities remain future work:

- Shared data structures.
- Dataset metadata and identifier management.
- Input preparation.
- Extended missing-data policies.
- NumPy and pandas adapters.
- Method-specific validation contracts.
- Integration with descriptive statistics.
- Integration with PCA and Correspondence Analysis.
- Further regression and integration testing.

Future development must preserve the explicit
data contracts, mathematical transparency,
numerical reliability, and reproducibility
principles established by UniStatLab.

Implementation may proceed incrementally
when the relevant requirements, tests,
and verification procedures have been defined.

The completion of this component does not
imply completion of the Data Management Layer,
the statistical computing package, or the
overall UniStatLab project.
