"""Validation utilities for UniStatLab numerical data."""

from math import isfinite, isnan
from typing import TypeAlias, cast


_Row: TypeAlias = list[object] | tuple[object, ...]
_Table: TypeAlias = list[object] | tuple[object, ...]


class DataValidationError(ValueError):
    """Base exception for numerical data validation errors."""


class DataShapeError(DataValidationError):
    """Raised when the input matrix has an invalid structure."""


class DataTypeError(DataValidationError):
    """Raised when a matrix cell has an unsupported type."""


class MissingDataError(DataValidationError):
    """Raised when a matrix contains a missing value."""


class NonFiniteValueError(DataValidationError):
    """Raised when a matrix contains an infinite value."""


def validate_numeric_matrix(data: object) -> tuple[int, int]:
    """Validate a two-dimensional numerical matrix.

    Accepted containers:
        Exact built-in list and tuple types.

    Accepted scalar types:
        Exact built-in int and float types.

    Missing values and non-finite floating-point values
    are rejected.

    The input is never modified or converted.

    Args:
        data: The numerical table to validate.

    Returns:
        A tuple containing the number of observations
        and the number of variables.

    Raises:
        DataShapeError: If the matrix structure is invalid.
        MissingDataError: If a missing value is detected.
        NonFiniteValueError: If an infinite value is detected.
        DataTypeError: If a cell has an unsupported type.
    """

    # 1. Validate the outer container.
    if type(data) is list:
        rows: _Table = cast(list[object], data)
    elif type(data) is tuple:
        rows = cast(tuple[object, ...], data)
    else:
        raise DataShapeError(
            "Input must be a built-in list or tuple of rows."
        )

    # 2. Reject an empty table.
    n_observations = len(rows)

    if n_observations == 0:
        raise DataShapeError(
            "The input matrix must contain at least one row."
        )

    # 3. Validate every row container before checking
    #    whether individual rows are empty.
    for row_index, row in enumerate(rows):
        if type(row) is not list and type(row) is not tuple:
            raise DataShapeError(
                f"Row {row_index} must be a built-in list or tuple."
            )

    # 4. Reject empty rows.
    for row_index in range(n_observations):
        row = cast(_Row, rows[row_index])

        if len(row) == 0:
            raise DataShapeError(
                f"Row {row_index} must contain at least one column."
            )

    # 5. Verify rectangular structure.
    first_row = cast(_Row, rows[0])
    n_variables = len(first_row)

    for row_index in range(1, n_observations):
        row = cast(_Row, rows[row_index])
        actual_columns = len(row)

        if actual_columns != n_variables:
            raise DataShapeError(
                f"Row {row_index} has {actual_columns} columns; "
                f"expected {n_variables}."
            )

    # 6. Validate cell values in row-major order.
    for row_index in range(n_observations):
        row = cast(_Row, rows[row_index])

        for column_index, value in enumerate(row):

            if value is None:
                raise MissingDataError(
                    f"Missing value at row {row_index}, "
                    f"column {column_index}."
                )

            if type(value) is int:
                continue

            if type(value) is float:
                if isnan(value):
                    raise MissingDataError(
                        f"Missing value at row {row_index}, "
                        f"column {column_index}."
                    )

                if not isfinite(value):
                    raise NonFiniteValueError(
                        f"Non-finite value at row {row_index}, "
                        f"column {column_index}."
                    )

                continue

            raise DataTypeError(
                f"Unsupported numerical type at row {row_index}, "
                f"column {column_index}."
            )

    return n_observations, n_variables
