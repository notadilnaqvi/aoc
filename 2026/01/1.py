def read_from_file(file: str):
  data = None
  with open(file) as f:
    data = f.read()
  return data

def solve(file_path: str) -> None:
  file_contents = read_from_file(file_path)
  ids = map(int,file_contents.split('\n'))

  counts = {}

  for i in ids:
    if i in counts:
      counts[i] += 1
    else:
      counts[i] = 0

  sorted_counts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))
  sorted_ids = list(sorted_counts.keys())
  ans = sorted_ids[0] * sorted_ids[1] * sorted_ids[2]
  print(ans)
  

solve('input.txt')