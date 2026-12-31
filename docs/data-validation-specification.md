
# UniStatLab — Data Validation Specification

**Document status:** Draft for review  
**Specification version:** 0.1.0  
**Target module:** `unistatlab.data.validation`  
**Target file:** `src/unistatlab/data/validation.py`  
**Minimum Python version:** 3.11  
**Runtime dependencies:** Python standard library only  
**Implementation status:** Not implemented

---

## 1. Purpose

This document defines the requirements for the initial
numerical data validation component of UniStatLab.

The component establishes a predictable validation
boundary for numerical tabular inputs before they are
passed to statistical or mathematical procedures.

Its primary responsibilities are to:

- Validate input container structure.
- Validate matrix dimensions.
- Validate supported numerical scalar types.
- Detect missing values.
- Detect non-finite floating-point values.
- Produce clear and deterministic validation errors.
- Preserve the original input.

This specification defines intended behaviour.
It does not claim that the component has already
been implemented, tested, or scientifically validated.

## 2. Architectural Context

The component belongs to the Data Management Layer
described in `docs/architecture.md`.

It supports the architectural requirements for
explicit input validation, data integrity, and
separation of responsibilities.

The component must remain independent of:

- Principal Component Analysis.
- Correspondence Analysis.
- Statistical estimation procedures.
- Numerical decomposition algorithms.
- Visualization frameworks.
- Graphical user interfaces.

Method-specific requirements must be implemented
inside their respective scientific components.

This specification covers only the initial low-level
numerical matrix validation function.

It does not complete every responsibility of the
Data Management Layer. Dataset identifiers,
variable metadata, observation metadata, provenance,
and input preparation require separate specifications
or components.

No unnecessary third-party dependencies may be
introduced for this initial functionality.

## 3. Scope

### 3.1 Included in the Initial Scope

The initial validator will support:

- Two-dimensional numerical tables.
- Non-empty observation dimensions.
- Non-empty variable dimensions.
- Rectangular row structures.
- Python built-in integer values.
- Python built-in floating-point values.
- Missing-value detection.
- Non-finite floating-point detection.
- Explicit structural and numerical errors.
- Original input preservation.

### 3.2 Excluded from the Initial Scope

The following capabilities are explicitly deferred:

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

They must be specified separately when introduced.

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

The initial implementation will accept only
the following built-in Python containers:

- `list`
- `tuple`

Both the outer table and every individual row
must be an exact built-in `list` or `tuple`.

Container subclasses are not supported in
the initial implementation.

The following containers are not accepted:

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

NumPy and pandas support must be introduced
through separately specified adapters.

This restriction provides a simple, explicit,
and dependency-free initial input contract.

### 4.3 Rectangular Structure

Every row must contain exactly the same number
of elements.

The following conditions must be rejected:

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

The initial implementation explicitly accepts:

- Built-in Python integers (`int`).
- Built-in Python floating-point values (`float`).

Only exact built-in types are supported.

Boolean values and numerical subclasses
are not accepted.

### 5.2 Rejected Values

The validator must reject:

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

The following examples are structurally valid
numerical values:

    -5
    0
    0.0
    -0.0
    3.75

Restrictions such as non-negative contingency
frequencies belong to the Correspondence Analysis
input contract.

Constant variables and zero-variance matrices
must not be rejected solely by this general validator.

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

The initial validator must recognize and reject:

- `None`.
- IEEE floating-point NaN.

Missing values must produce a dedicated
`MissingDataError`.

### 6.2 Non-Finite Values

Positive and negative floating-point infinity
must be rejected.

The validator must recognize:

- Positive infinity.
- Negative infinity.

These values must produce a dedicated
`NonFiniteValueError`.

NaN must be classified as missing data,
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

## 8. Proposed Public Function

The initial public function is:

    validate_numeric_matrix(data: object) -> tuple[int, int]

Proposed module:

    unistatlab.data.validation

### 8.1 Successful Validation

If validation succeeds, the function returns:

    (n_observations, n_variables)

For example:

    [[1, 2], [3, 4], [5, 6]]

must return:

    (3, 2)

The returned tuple describes the validated
matrix dimensions.

The function does not return a converted matrix,
a modified copy, or a transformed dataset.

### 8.2 Failed Validation

Invalid input must raise a documented exception.

The proposed exception hierarchy is:

    DataValidationError(ValueError)
        DataShapeError
        DataTypeError
        MissingDataError
        NonFiniteValueError

All specialized exceptions must inherit
from `DataValidationError`.

All public exception classes and the validation
function must be available from the proposed
`unistatlab.data.validation` module.

Top-level package re-exports are outside
the initial API requirement.

### 8.3 Error Information

Error messages must identify the nature
and location of the problem.

Cell positions must use zero-based indexing.

Examples:

    Missing value at row 2, column 1.

    Non-finite value at row 0, column 3.

    Unsupported numerical type at row 1, column 2.

    Row 2 has 2 columns; expected 3.

Error messages must not disclose actual cell
contents unnecessarily.

### 8.4 Deterministic Error Ordering

Validation must follow a deterministic sequence.

The required order is:

1. Validate the outer container type.
2. Check that the outer table is non-empty.
3. Validate every row container.
4. Check that every row is non-empty.
5. Check that all rows have identical lengths.
6. Validate cell values in row-major order.

All structural checks must be completed
before numerical cell validation begins.

The first detected structural error must be reported
before any cell-level error.

During cell validation, the first invalid cell
in row-major order must be reported.

This rule guarantees deterministic error selection.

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

A general numerical matrix validator may accept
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

The implementation must:

- Use the Python standard library only.
- Avoid unnecessary data copies.
- Avoid global mutable state.
- Produce deterministic results.
- Keep validation logic independent of presentation.
- Remain compatible with Python >= 3.11.
- Use explicit and readable type checks.

Expected computational complexity:

- Time complexity: O(n p).
- Additional working memory: O(1), excluding
  the input and any generated exception object.

The implementation must not introduce
a numerical backend solely for basic validation.

Floating-point finiteness checks must be applied
to accepted floating-point values.

Arbitrary-precision integers must not be converted
to floating-point values during validation.

## 11. Testing Specification

The implementation must include a dedicated
unit test module:

    tests/test_data_validation.py

Tests must cover all requirements in this document.

### 11.1 Valid Inputs

Tests must include:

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

Tests must include:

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

Tests must include:

- Numeric strings.
- Arbitrary strings.
- Boolean values.
- Complex numbers.
- Decimal values.
- Fraction values.
- Unsupported objects.
- Mixed valid and invalid numerical entries.

### 11.4 Missing-Value Errors

Tests must include:

- `None`.
- Floating-point NaN.

Each must raise `MissingDataError`.

### 11.5 Non-Finite Errors

Tests must include:

- Positive floating-point infinity.
- Negative floating-point infinity.

Each must raise `NonFiniteValueError`.

### 11.6 Data Integrity Tests

Tests must verify that:

- Original values remain unchanged.
- Original row ordering remains unchanged.
- Original column ordering remains unchanged.
- Original containers remain unchanged.
- No implicit conversion occurs.
- Returned dimensions match the actual input dimensions.

### 11.7 Deterministic Error Tests

Tests must verify:

- Correct exception classes.
- Correct row positions.
- Correct column positions.
- Correct structural error precedence.
- Correct row-major cell error ordering.
- Stable and informative error messages.

### 11.8 Boundary and Regression Tests

Tests must cover:

- Minimum valid dimensions.
- Very large integer values.
- Negative and zero values.
- Multiple simultaneous input defects.
- Previously detected defects after subsequent changes.

## 12. Software Verification

Unit tests alone cannot establish
the scientific validity of future analytical methods.

Verification of this component must include:

- Contract-based testing.
- Structural validation testing.
- Numerical input testing.
- Boundary-condition testing.
- Data-integrity testing.
- Deterministic error testing.
- Regression testing.
- Integration testing with future data components.

All specified validation branches must be exercised
by appropriate tests.

Test coverage measurements may provide useful
evidence but must not be treated as proof
of complete correctness.

The validation component must be tested using
every Python version in the active CI matrix.

No claim of complete correctness or absence
of defects may be based solely on passing tests.

## 13. Acceptance Criteria

The implementation may be considered ready
for technical review only when:

1. Every applicable requirement in this
   specification has been implemented.

2. All required unit tests have been written.

3. Valid inputs return the correct dimensions.

4. Invalid containers produce documented errors.

5. Invalid numerical values produce documented errors.

6. Missing and non-finite values are classified correctly.

7. Error ordering is deterministic.

8. The original input remains unchanged.

9. No undocumented conversion or imputation occurs.

10. The public function and exceptions are documented.

11. The test suite passes on the active CI matrix.

12. GitHub Actions reports successful completion
    for the relevant implementation commit.

13. The implementation, tests, and documentation
    have been reviewed together.

Acceptance means that the component satisfies
its specified software contract to the extent
supported by the completed verification evidence.

It does not establish that the entire UniStatLab
project is complete or scientifically validated.

## 14. Traceability to Project Architecture

This specification supports the following
existing sections of `docs/architecture.md`:

- Section 4.4: Explicit Data Validation.
- Section 5.3: Data Management Layer.
- Section 5.8: Testing and Validation Layer.
- Section 7.2: Missing Data.
- Section 7.3: Numerical Input Validation.
- Section 7.4: Data Integrity.
- Section 15.2: Unit Tests.
- Section 15.3: Integration Tests.
- Section 25, Stage 3: Data Processing.

This specification covers only the initial
numerical matrix validation function.

It does not claim to complete all activities
listed in Stage 3 of the architectural roadmap.

## 15. Implementation Status

This document is a proposed specification.

At this stage:

- The specification has not yet been approved.
- The validation module has not been implemented.
- The proposed public function has not been created.
- The proposed exception classes have not been created.
- The dedicated unit test module has not been created.
- The specified tests have not been executed.
- No scientific validation claim is made.

Implementation may begin only after the
specification and its input contract have
been reviewed and approved.
