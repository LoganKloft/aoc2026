from pathlib import Path

class operation:
    def __init__(self, value: str):
        self._type = None
        self._operand1 = None
        self._operand2 = None

        if '*' in value:
            idx = value.index('*')
            self._operand1 = int(value[idx + 1:-1])
            self._type = "multiply"
        elif '/' in value:
            idx = value.index('/')
            self._operand1 = int(value[idx + 1:-1])
            self._type = "divide"
        elif '->' in value:
            idx = value.index('-')
            self._operand1 = int(value[1:idx])
            self._operand2 = int(value[idx + 2:-1])
            self._type = "replace"
        elif '[oct]' in value:
            self._type = "oct"
        elif '[bksp]' in value:
            self._type = "bksp"
        else:
            self._operand1 = int(value[1:-1])
            self._type = "append"

    def apply(self, value: int) -> int:
        match self._type:
            case "append":
                return self._append(value)
            case "multiply":
                return self._multiply(value)
            case "divide":
                return self._divide(value)
            case "replace":
                return self._replace(value)
            case "oct":
                return self._oct(value)
            case "bksp":
                return self._bksp(value)
        return 0
            

    def _append(self, value: int) -> int:
        return int(str(value) + str(self._operand1)) if self._operand1 is not None else 0

    def _multiply(self, value: int) -> int:
        return value * self._operand1 if self._operand1 is not None else 0

    def _divide(self, value: int) -> int:
        return value // self._operand1 if self._operand1 is not None else 0

    def _replace(self, value: int) -> int:
        return int(str(value).replace(str(self._operand1), str(self._operand2))) if self._operand1 is not None else 0

    def _oct(self, value: int) -> int:
        return int(oct(value)[2:])

    def _bksp(self, value: int) -> int:
        temp = str(value)
        if len(temp) == 1:
            return 0
        return int(temp[:-1])

with open(Path(__file__).with_name("input.txt")) as input:
    operators = input.readline().strip().split()
    operators = [operation(operator) for operator in operators]

    values = [0]
    seen = set(values)

    while len(values):
        next_values = []
        for value in values:
            for operator in operators:
                next_value = operator.apply(value)
                if len(str(next_value)) > 4:
                    continue
                
                if next_value not in seen:
                    seen.add(next_value)
                    next_values.append(next_value)
        values = next_values

    result = 0
    for value in seen:
        result += value

    print(result)