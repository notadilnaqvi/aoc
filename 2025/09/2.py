# def read_from_file(file: str):
#   data = None
#   with open(file) as f:
#     data = f.read()
#   return data

# def get_all_points_within_a_rectangle(point_a, point_b):
#   all_xs = list(range(min(point_a["x"], point_b["x"]), max(point_a["x"], point_b["x"]) + 1))
#   all_ys = list(range(min(point_a["y"], point_b["y"]), max(point_a["y"], point_b["y"]) + 1))

#   points = []
#   for x in all_xs:
#     for y in all_ys:
#       points.append({"x": x, "y": y})
  
#   return points

# def calc_area(point_a, point_b):
#   L = abs(point_a['x'] - point_b['x']) + 1
#   W = abs(point_a['y'] - point_b['y']) + 1

#   if L == 0:
#     return W
#   elif W == 0:
#     return L
#   else:
#     return L * W
  
# def is_rectangle_within_polygon(point_a, point_b, polygon):
#   all_points_within_a_rectangle = get_all_points_within_a_rectangle(point_a, point_b)
#   print("points:",point_a, point_b)
#   print("reactangle points:",all_points_within_a_rectangle, "polygon:",polygon)
#   for point_in_rectangle in all_points_within_a_rectangle:
#     if not is_point_inside_polygon(point_in_rectangle, polygon):
#       return False
  
#   return True

def is_point_inside_polygon(p, polygon):
  intersections_count = 0
  points_count = len(polygon)
  p1 = polygon[0]

  # Point is ON the polygon
  if p1["x"] == p["x"] and p1["y"] == p["y"]:
    return True

  for i in range(1, points_count):
    p2 = polygon[i % points_count]

    # Point is ON the polygon
    if p2["x"] == p["x"] and p2["y"] == p["y"]:
      return True

    if p["y"] > min([p1["y"], p2["y"]]):
      if p["y"] <= max([p1["y"], p2["y"]]):
        if p["x"] <= max([p1["x"], p2["x"]]):
          if p1["y"] != p2["y"]:
            x_intersection = (p["y"] - p1["y"]) * (p2["x"] - p1["x"]) / (p2["y"] - p1["y"]) + p1["x"]
            if p1["x"] == p2["x"] or p["x"] <= x_intersection:
              intersections_count = intersections_count + 1

    p1 = p2

  return not (intersections_count % 2 == 0)


# def solve(file_path: str) -> None:
#   file_contents = read_from_file(file_path)

#   polygon = [{"x": int(row.split(',')[0]), "y": int(row.split(',')[1])} for row in file_contents.split('\n')]

#   # print(polygon)
#   areas = []
#   for i in range(0, len(polygon)):
#     for j in range(i + 1, len(polygon)):
#       area = calc_area(polygon[i], polygon[j])
#       if area == 24:
#         is_rectangle_within_polygon(polygon[i], polygon[j], polygon)

#   # print(areas)
      
  
# solve('sample.txt')

points = [
  { "x": 2, "y": 3 },
  { "x": 2, "y": 4 },
  { "x": 2, "y": 5 },
  { "x": 3, "y": 3 },
  { "x": 3, "y": 4 },
  { "x": 3, "y": 5 },
  { "x": 4, "y": 3 },
  { "x": 4, "y": 4 },
  { "x": 4, "y": 5 },
  { "x": 5, "y": 3 },
  { "x": 5, "y": 4 },
  { "x": 5, "y": 5 },
  { "x": 6, "y": 3 },
  { "x": 6, "y": 4 },
  { "x": 6, "y": 5 },
  { "x": 7, "y": 3 },
  { "x": 7, "y": 4 },
  { "x": 7, "y": 5 },
  { "x": 8, "y": 3 },
  { "x": 8, "y": 4 },
  { "x": 8, "y": 5 },
  { "x": 9, "y": 3 },
  { "x": 9, "y": 4 },
  { "x": 9, "y": 5 },
]

polygon = [
  { "x": 7, "y": 1 },
  { "x": 11, "y": 1 },
  { "x": 11, "y": 7 },
  { "x": 9, "y": 7 },
  { "x": 9, "y": 5 },
  { "x": 2, "y": 5 },
  { "x": 2, "y": 3 },
  { "x": 7, "y": 3 },
];

for point in points:
  if not is_point_inside_polygon(point, polygon):
    print("not inside polygon", point)