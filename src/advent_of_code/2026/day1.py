from aocd import get_data

puzzle_input = get_data(day=1, year=2026)


def parse(puzzle_input: str) -> list[str]:
    return puzzle_input.splitlines()


def part1(data: str):

    id_frequency: dict[str, int] = {}
    for id in data:
        id_frequency[id] = id_frequency.get(id, 0) + 1

    top_tree = sorted(id_frequency.items(), key=lambda item: item[1], reverse=True)[:3]

    return int(top_tree[0][0]) * int(top_tree[1][0]) * int(top_tree[2][0])


def part2(data):

    id_frequency: dict[str, int] = {}
    for id in data:
        id_frequency[id] = id_frequency.get(id, 0) + 1

    top_tree = sorted(id_frequency.items(), key=lambda item: item[1])[:3]

    return int(top_tree[0][0]) * int(top_tree[1][0]) * int(top_tree[2][0])


if __name__ == "__main__":
    data = parse(puzzle_input)
    print(part1(data))
    print(part2(data))
