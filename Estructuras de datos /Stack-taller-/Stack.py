class Stack:
 

    def __init__(self):
        self._items = []

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from an empty stack")
        return self._items.pop()

    def top(self):
        if self.is_empty():
            raise IndexError("Top from an empty stack")
        return self._items[-1]

    def __str__(self):
        return f"Stack({self._items})"


class Calculator:
 
    def __init__(self):
        self.current_value = 0
        self.history = Stack()

    def add(self, number: float) -> None:
    
        self.history.push(self.current_value)
        self.current_value += number
        print(f"Added {number} | Current value: {self.current_value}")

    def subtract(self, number: float) -> None:
       
        self.history.push(self.current_value)
        self.current_value -= number
        print(f"Subtracted {number} | Current value: {self.current_value}")

    def multiply(self, number: float) -> None:
        
        self.history.push(self.current_value)
        self.current_value *= number
        print(f"Multiplied by {number} | Current value: {self.current_value}")

    def divide(self, number: float) -> None:
        
        if number == 0:
            print("Error: Division by zero")
            return
        self.history.push(self.current_value)
        self.current_value /= number
        print(f"Divided by {number} | Current value: {self.current_value}")

    def undo(self) -> None:
        
        try:
            self.current_value = self.history.pop()
            print(f"Undo performed | Current value: {self.current_value}")
        except IndexError:
            print("Nothing to undo.")

    def show_value(self) -> None:
        
        print(f"Current value: {self.current_value}")


if __name__ == "__main__":
    calc = Calculator()
    calc.add(10)
    calc.multiply(2)
    calc.subtract(5)
    calc.show_value()

    calc.undo()
    calc.show_value()

    calc.undo()
    calc.show_value()
