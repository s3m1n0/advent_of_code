from aocd import get_data

puzzle_input = get_data(day=2, year=2026)


def parse(puzzle_input: str) -> list[str]:
    return puzzle_input.strip()


COLOR_POSITIONS: dict[str, int] = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def calculate_distance(pos1: str, pos2: str) -> int:
    distance = (COLOR_POSITIONS[pos1] - COLOR_POSITIONS[pos2]) % 6

    if distance == 0:
        distance = 6

    return distance


def part1(data: str):
    solution = 0
    position = "r"
    for color in data:
        solution += calculate_distance(color, position)
        position = color

    return solution


def part2(data):
    solution = 0
    position = "r"

    color_frequency: dict[str, int] = {}
    for color in data:
        color_frequency[color] = color_frequency.get(color, 0) + 1

    while sum(color_frequency.values()) > 0:
        best_color = max(
            (color for color, frequency in color_frequency.items() if frequency > 0),
            key=lambda color: calculate_distance(color, position),
        )

        solution += calculate_distance(best_color, position)

        color_frequency[best_color] -= 1

        position = best_color

    return solution


if __name__ == "__main__":
    data = parse(puzzle_input)
    print(part1(data))
    print(part2(data))
