# Items

class Item:

    def __init__(self, name: str, description: str, value: int) -> None:
        self.name = name
        self.description = description
        self.value = value

    def __repr__(self) -> str:
        return f"{self.name}, Value: {self.value} - {self.description} | (ITEM)"