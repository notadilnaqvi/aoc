def read_from_file(file: str):
    data = None
    with open(file) as f:
        data = f.read()
    return data


def calculate_area(point_a, point_b):
    L = abs(point_a['x'] - point_b['x']) + 1
    W = abs(point_a['y'] - point_b['y']) + 1

    if L == 0:
        return W
    elif W == 0:
        return L
    else:
        return L * W


def solve(file_path: str) -> None:
    file_contents = read_from_file(file_path)

    points = [{"x": int(row.split(',')[0]), "y": int(row.split(',')[1])}
              for row in file_contents.split('\n')]

    areas = []
    for i in range(0, len(points)):
        for j in range(i + 1, len(points)):
            areas.append(calculate_area(points[i], points[j]))

    print(max(areas))


solve('input.txt')
