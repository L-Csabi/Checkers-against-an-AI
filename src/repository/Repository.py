class Repository():

    """
    matrix_field: list of lists
    """
    def __init__(self):
        self.matrix_field = []

    """
    Add a new list to the list of lists
    :param matrix_field: list of lists
    :param lst_field: a new list 
    """
    def add_row(self, lst_field):
        self.matrix_field.append(lst_field)

    def get_matrix(self):
        return self.matrix_field