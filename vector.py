import math


class Vector:
    def __init__(self, *args):
        try:

            if len(args) == 1 and isinstance(args[0], (list, tuple)):
                self._data = tuple(float(x) for x in args[0])
            else:
                self._data = tuple(float(x) for x in args)

            if len(self._data) == 0:
                raise ValueError("Вектор не может быть пустым")
        except (TypeError, ValueError):
            raise ValueError("Некорректные координаты вектора")


    def __add__(self, other):
        self._check_vector(other)
        self._check_dim(other)
        return Vector([a + b for a, b in zip(self._data, other._data)])


    def __sub__(self, other):
        self._check_vector(other)
        self._check_dim(other)
        return Vector([a - b for a, b in zip(self._data, other._data)])


    def __eq__(self, other):
        self._check_vector(other)
        return self._data == other._data


    def dot(self, other):
        self._check_vector(other)
        self._check_dim(other)
        return sum(a * b for a, b in zip(self._data, other._data))


    def to_tuple(self):
        return self._data


    def __str__(self):
        return "<" + ", ".join(str(x) for x in self._data) + ">"


    @property
    def magnitude(self):
        return math.sqrt(sum(x ** 2 for x in self._data))


    @property
    def x(self):
        return self._get_component(0)

    @property
    def y(self):
        return self._get_component(1)

    @property
    def z(self):
        return self._get_component(2)

    # Вспомогательные методы
    def _get_component(self, index):
        try:
            return self._data[index]
        except IndexError:
            raise AttributeError("У вектора нет такой компоненты")

    def _check_vector(self, other):
        if not isinstance(other, Vector):
            raise TypeError("Операция возможна только с Vector")

    def _check_dim(self, other):
        if len(self._data) != len(other._data):
            raise ValueError("Размерности векторов не совпадают")
