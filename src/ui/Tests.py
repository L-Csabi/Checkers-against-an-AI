import unittest
from src.domain.Domain import Field
from src.repository.Repository import Repository
from src.service.Service import Service


class TestDomain(unittest.TestCase):

    def test_field_creation(self):
        field = Field(11,"B")
        self.assertEqual(field.coord, 11)
        self.assertEqual(field.value, "B")

class TestService(unittest.TestCase):

    def setUp(self):
        repository = Repository()
        self.service = Service(repository)
        field1 = Field(11, "B")
        field2 = Field(12, "B")
        field3 = Field(13, "B")
        field4 = Field(14, "B")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)

    def test_row_add(self):
        field1 = Field(21, "B")
        field2 = Field(22, "B")
        field3 = Field(23, "B")
        field4 = Field(24, "B")
        lst_field = [field1, field2, field3, field4]
        self.service.add_row(lst_field)
        self.assertEqual(len(self.service.repository.matrix_field), 2)
        self.assertEqual(self.service.repository.matrix_field[1], lst_field)

    def test_get_field_value(self):
        self.assertEqual(self.service.get_field_value(11), "B")

    def test_move(self):
        self.assertEqual(self.service.validate_move(11,12,"B"), False)
        matrix = self.service.get_matrix()
        for row in matrix:
            for i in range(4):
                if row[i].coord == 12:
                    row[i].value = "X"
        self.assertEqual(self.service.get_field_value(12), "X")
        self.service.move_marble(11, 12, "B")
        self.assertEqual(self.service.get_field_value(11), "X")
        self.assertEqual(self.service.get_field_value(12), "B")

    def test_capture(self):
        self.assertEqual(self.service.validate_capture(11, 12, "B"), False)
        matrix = self.service.get_matrix()
        for row in matrix:
            for i in range(4):
                if row[i].coord == 13:
                    row[i].value = "W"
        self.assertEqual(self.service.get_field_value(13), "W")
        self.service.capture(11, 13, "B")
        self.assertEqual(self.service.get_field_value(11), "X")
        self.assertEqual(self.service.get_field_value(13), "B")


if __name__ == '__main__':
    unittest.main()