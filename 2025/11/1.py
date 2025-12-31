import math

def read_from_file(file: str):
  data = None
  with open(file) as f:
    data = f.read()
  return data


def traverse(start, end, connections):

  outputs = connections[start]

  if end in outputs:
    # use "wc -l" to find the number of times we find out in bash
    print("found out!")
    return
  
  for output in outputs:
    traverse(output, end, connections)

def solve(file_path: str) -> None:
  file_contents = read_from_file(file_path)

  connections = {}

  for line in file_contents.splitlines():
    device = line.split(":")[0]
    outputs =  line.split(":")[1].strip().split(" ")
    connections[device] = outputs

  traverse('you', 'out', connections)

solve('input.txt') 