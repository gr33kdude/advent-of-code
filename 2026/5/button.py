from typing import override, final

class Button:
    def _press(self, inp):
        pass

    @final
    def press(self, inp):
        assert type(inp) == int, f"{repr(inp)}"
        return self._press(inp)

    def __str__(self):
        return f"[{self.tag}]"

class UnaryButton(Button):
    @override
    def __init__(self, first):
        assert type(first) == int
        self.first = first

    @override
    def __str__(self):
        return f"[{self.tag}{self.first}]"

class BinaryButton(Button):
    @override
    def __init__(self, first, second):
        assert type(first) == int
        assert type(second) == int
        self.first = first
        self.second = second

    @override
    def __str__(self):
        return f"[{self.first}{self.tag}{self.second}]"

class Append(UnaryButton):
    tag = ""

    @override
    def _press(self, inp):
        assert type(inp) == int
        return inp * 10 + self.first

class Mul(UnaryButton):
    tag = "*"

    @override
    def _press(self, inp):
        assert type(inp) == int
        return inp * self.first

class Div(UnaryButton):
    tag = "/"

    @override
    def _press(self, inp):
        assert type(inp) == int
        return inp // self.first

class Transform(BinaryButton):
    tag = "->"

    @override
    def _press(self, inp):
        s = str(inp)
        F = str(self.first)
        S = str(self.second)

        return int(s.replace(F, S), 10)

class Octal(Button):
    tag = "oct"

    @override
    def _press(self, inp):
        return int(f"{inp:o}", 10)

class Backspace(Button):
    tag = "bksp"

    @override
    def _press(self, inp):
        lsd = inp % 10
        return (inp - lsd) // 10

