class Field:

    """
    coord: the position of the field
    value: the value of the field(X, B or W)
    """
    def __init__(self, coord, value):
        self.__coord = coord
        self.__value = value

    @property
    def coord(self):
        return self.__coord

    @property
    def value(self):
        return self.__value

    @value.setter
    def value(self, value):
        self.__value = value