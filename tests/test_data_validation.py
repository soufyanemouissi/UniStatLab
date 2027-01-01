"""Contract tests for the UniStatLab numerical data validator."""

import unittest
from decimal import Decimal
from fractions import Fraction

from unistatlab.data.validation import (
    DataShapeError,
    DataTypeError,
    DataValidationError,
    MissingDataError,
    NonFiniteValueError,
    validate_numeric_matrix,
)


class ListSubclass(list):
    """A list subclass rejected by the exact-container contract."""


class TupleSubclass(tuple):
    """A tuple subclass rejected by the exact-container contract."""


class IntSubclass(int):
    """An int subclass rejected by the exact scalar-type contract."""


class FloatSubclass(float):
    """A float subclass rejected by the exact scalar-type contract."""


class TestValidationExceptionHierarchy(unittest.TestCase):

    def test_base_exception_inherits_from_value_error(self):
        self.assertTrue(issubclass(DataValidationError, ValueError))

    def test_specialized_exceptions_inherit_from_base_exception(self):
        for exception_type in (
            DataShapeError,
            DataTypeError,
            MissingDataError,
            NonFiniteValueError,
        ):
            with self.subTest(exception_type=exception_type.__name__):
                self.assertTrue(
                    issubclass(exception_type, DataValidationError)
                )


class TestValidateNumericMatrixValidInputs(unittest.TestCase):

    def test_accepts_single_cell_matrix(self):
        self.assertEqual(validate_numeric_matrix([[7]]), (1, 1))

    def test_accepts_zero_integer(self):
        self.assertEqual(validate_numeric_matrix([[0]]), (1, 1))

    def test_accepts_negative_integer(self):
        self.assertEqual(validate_numeric_matrix([[-1]]), (1, 1))

    def test_accepts_single_observation_matrix(self):
        self.assertEqual(validate_numeric_matrix([[1, 2.5, -3]]), (1, 3))

    def test_accepts_multiple_observations_and_variables(self):
        matrix = [[1, 2], [3, 4], [5, 6]]
        self.assertEqual(validate_numeric_matrix(matrix), (3, 2))

    def test_accepts_outer_list_with_list_rows(self):
        self.assertEqual(validate_numeric_matrix([[1], [2]]), (2, 1))

    def test_accepts_outer_tuple_with_tuple_rows(self):
        self.assertEqual(
            validate_numeric_matrix(((1, 2), (3, 4))),
            (2, 2),
        )

    def test_accepts_mixed_list_and_tuple_rows(self):
        matrix = [[1, 2], (3.0, 4.0)]
        self.assertEqual(validate_numeric_matrix(matrix), (2, 2))

    def test_accepts_negative_zero_and_finite_floats(self):
        matrix = [[-0.0, 0.0], [-1.25, 3.5]]
        self.assertEqual(validate_numeric_matrix(matrix), (2, 2))

    def test_accepts_very_large_python_integer(self):
        matrix = [[10**1000]]
        self.assertEqual(validate_numeric_matrix(matrix), (1, 1))


class TestValidateNumericMatrixStructuralErrors(unittest.TestCase):

    def test_rejects_empty_outer_containers(self):
        for matrix in ([], ()):
            with self.subTest(matrix_type=type(matrix).__name__):
                with self.assertRaises(DataShapeError):
                    validate_numeric_matrix(matrix)

    def test_rejects_invalid_outer_container_types(self):
        invalid_inputs = (
            "not a table",
            b"not a table",
            bytearray(b"not a table"),
            {"row": [1]},
            {1, 2},
            iter([[1]]),
            (row for row in [[1]]),
            None,
            1,
            ListSubclass([[1]]),
            TupleSubclass(([1],)),
        )

        for matrix in invalid_inputs:
            with self.subTest(input_type=type(matrix).__name__):
                with self.assertRaises(DataShapeError):
                    validate_numeric_matrix(matrix)

    def test_rejects_invalid_row_container_types(self):
        invalid_rows = (
            "12",
            b"12",
            bytearray(b"12"),
            {"value": 1},
            {1, 2},
            iter([1, 2]),
            (value for value in (1, 2)),
            ListSubclass([1, 2]),
            TupleSubclass((1, 2)),
        )

        for row in invalid_rows:
            with self.subTest(row_type=type(row).__name__):
                with self.assertRaises(DataShapeError):
                    validate_numeric_matrix([[0, 0], row])

    def test_rejects_one_dimensional_input(self):
        with self.assertRaises(DataShapeError):
            validate_numeric_matrix([1, 2, 3])

    def test_rejects_empty_rows(self):
        for matrix in ([[]], [[], [1]], [[1], []]):
            with self.subTest(matrix=matrix):
                with self.assertRaises(DataShapeError):
                    validate_numeric_matrix(matrix)

    def test_rejects_rows_with_inconsistent_lengths(self):
        with self.assertRaises(DataShapeError):
            validate_numeric_matrix([[1, 2], [3]])

        with self.assertRaises(DataShapeError):
            validate_numeric_matrix([[1], [2, 3]])


class TestValidateNumericMatrixNumericalTypeErrors(unittest.TestCase):

    def test_rejects_unsupported_scalar_types(self):
        invalid_values = (
            "1",
            "not a number",
            True,
            False,
            1 + 2j,
            Decimal("1.5"),
            Fraction(1, 2),
            object(),
            IntSubclass(1),
            FloatSubclass(1.5),
        )

        for value in invalid_values:
            with self.subTest(value_type=type(value).__name__):
                with self.assertRaises(DataTypeError):
                    validate_numeric_matrix([[value]])

    def test_reports_unsupported_value_position(self):
        with self.assertRaises(DataTypeError) as context:
            validate_numeric_matrix([[1, 2], [3, "invalid"]])

        self.assertRegex(
            str(context.exception),
            r"(?i)row 1, column 1",
        )


class TestValidateNumericMatrixMissingValues(unittest.TestCase):

    def test_rejects_none_as_missing(self):
        with self.assertRaises(MissingDataError) as context:
            validate_numeric_matrix([[1, None]])

        self.assertRegex(
            str(context.exception),
            r"(?i)row 0, column 1",
        )

    def test_rejects_nan_as_missing(self):
        with self.assertRaises(MissingDataError) as context:
            validate_numeric_matrix([[1], [float("nan")]])

        self.assertRegex(
            str(context.exception),
            r"(?i)row 1, column 0",
        )


class TestValidateNumericMatrixNonFiniteValues(unittest.TestCase):

    def test_rejects_positive_infinity(self):
        with self.assertRaises(NonFiniteValueError) as context:
            validate_numeric_matrix([[float("inf")]])

        self.assertRegex(
            str(context.exception),
            r"(?i)row 0, column 0",
        )

    def test_rejects_negative_infinity(self):
        with self.assertRaises(NonFiniteValueError) as context:
            validate_numeric_matrix([[1], [float("-inf")]])

        self.assertRegex(
            str(context.exception),
            r"(?i)row 1, column 0",
        )


class TestValidateNumericMatrixDataIntegrity(unittest.TestCase):

    def test_validation_does_not_modify_original_input(self):
        first_row = [1, 2.5]
        second_row = (3, -0.0)
        matrix = [first_row, second_row]

        original_outer = matrix
        original_first_row = matrix[0]
        original_second_row = matrix[1]

        original_values = [
            first_row.copy(),
            tuple(second_row),
        ]

        original_types = [
            [type(value) for value in first_row],
            [type(value) for value in second_row],
        ]

        result = validate_numeric_matrix(matrix)

        self.assertEqual(result, (2, 2))
        self.assertIs(matrix, original_outer)
        self.assertIs(matrix[0], original_first_row)
        self.assertIs(matrix[1], original_second_row)
        self.assertEqual(matrix, original_values)

        self.assertEqual(
            [[type(value) for value in row] for row in matrix],
            original_types,
        )


class TestValidateNumericMatrixErrorOrdering(unittest.TestCase):

    def test_structural_errors_precede_cell_errors(self):
        matrix = [[object(), 2], [3]]

        with self.assertRaises(DataShapeError) as context:
            validate_numeric_matrix(matrix)

        self.assertRegex(str(context.exception), r"(?i)row 1")

    def test_all_row_containers_are_checked_before_cell_values(self):
        matrix = [[object()], "not a row"]

        with self.assertRaises(DataShapeError) as context:
            validate_numeric_matrix(matrix)

        self.assertRegex(str(context.exception), r"(?i)row 1")

    def test_row_containers_are_checked_before_empty_rows(self):
        matrix = [[], "not a row"]

        with self.assertRaises(DataShapeError) as context:
            validate_numeric_matrix(matrix)

        self.assertRegex(str(context.exception), r"(?i)row 1")

    def test_empty_row_is_reported_before_length_mismatch(self):
        matrix = [[], [1]]

        with self.assertRaises(DataShapeError) as context:
            validate_numeric_matrix(matrix)

        self.assertRegex(str(context.exception), r"(?i)row 0")

    def test_cell_errors_follow_row_major_order(self):
        matrix = [[1, float("inf")], [None, 2]]

        with self.assertRaises(NonFiniteValueError) as context:
            validate_numeric_matrix(matrix)

        self.assertRegex(
            str(context.exception),
            r"(?i)row 0, column 1",
        )

    def test_first_invalid_cell_is_reported_deterministically(self):
        matrix = [[None, float("inf")], [object(), 1]]

        first_error = None

        for _ in range(2):
            with self.assertRaises(MissingDataError) as context:
                validate_numeric_matrix(matrix)

            current_error = (
                type(context.exception),
                str(context.exception),
            )

            if first_error is None:
                first_error = current_error
            else:
                self.assertEqual(current_error, first_error)

        self.assertRegex(
            first_error[1],
            r"(?i)row 0, column 0",
        )


if __name__ == "__main__":
    unittest.main()
