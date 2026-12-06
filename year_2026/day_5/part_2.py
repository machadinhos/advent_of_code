from itertools import product

from utils import load_data


def apply_instruction(input: int, instruction: str) -> int:
    is_zero = input == 0
    if instruction.isdigit():
        return int(instruction if is_zero else str(input) + instruction)
    elif instruction.startswith("*") and instruction[1:].isdigit():
        return input * int(instruction[1:])
    elif instruction.startswith("/") and instruction[1:].isdigit():
        return input // int(instruction[1:])
    elif instruction == "oct":
        return int(oct(input).lstrip("0").lstrip("o"))
    elif instruction == "bksp":
        return 0 if is_zero else int(str(input)[:-1] or 0)
    elif (
        len(nums := instruction.split("->")) == 2
        and nums[0].isdigit()
        and nums[1].isdigit()
    ):
        return int(str(input).replace(nums[0], nums[1]))

    raise ValueError(f"Unknown instruction: {instruction}")


def main():
    data = load_data()

    unique_results: set[int] = set()
    unfound_results = [0]
    while unfound_results:
        value = unfound_results.pop()
        for instruction in data:
            result = apply_instruction(value, instruction)
            if result > 9999:
                continue
            if result not in unique_results:
                unique_results.add(result)
                unfound_results.append(result)

    print(sum(unique_results))


if __name__ == "__main__":
    main()
