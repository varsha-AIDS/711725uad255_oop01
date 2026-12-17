from item import Item


class Book(Item):
    def __init__(self, title, author, available=1):
        super().__init__(title, author)
        self.available = available

    def describe(self):
        return f"{self.title} by {self.author} ({self.available} available)"

    def loan_days(self):
        return 14

    @classmethod
    def from_line(cls, line):
        title, author, available = line.split(";")
        return cls(title, author, int(available))

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.available})"

    def __eq__(self, other):
        return (
            isinstance(other, Book)
            and self.title == other.title
            and self.author == other.author
        )