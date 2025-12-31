import math

def read_from_file(file: str):
  data = None
  with open(file) as f:
    data = f.read()
  return data
  

def traverse(device, connections):

  if device == 'out':
    print('done:', device)
    return
  
  outputs = connections[device]
  print("not done:", device)

  for output in outputs:
    traverse(output, connections)
  
def solve(file_path: str) -> None:
  file_contents = read_from_file(file_path)

  connections = {}
  for line in file_contents.splitlines():
    device = line.split(":")[0]
    outputs =  line.split(":")[1].strip().split(" ")
    connections[device] = outputs

  branches = ['you']
  while(True):
    temp_branches = []
    print(branches)
    for branch in branches:
      temp_branches.append([[branches[0], o] for o in connections[branch]])
    
    branches = temp_branches
solve('sample-1.txt') 