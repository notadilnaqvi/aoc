import math

def read_from_file(file: str):
  data = None
  with open(file) as f:
    data = f.read()
  return data

buttons = ['a', 'b', 'c', 'd', 'e', 'f','g', 'h','i','j','k','l']

answer = 'bbacd'

def solve(file_path: str) -> None:
  # needs_work = True
  # buttons_required = 1
  # while needs_work:
  #   buttons_array = []
  #   for i in range(buttons_required):
  #     buttons_array.append(buttons)

  #   # print(buttons_array)
  #   for bs in buttons_array:
  #     print(bs)
  #   buttons_required = buttons_required + 1

  #   if (buttons_required >= 4):
  #     needs_work = False

  for a in range(len(buttons)):
    for b in range(len(buttons)):
      for c in range(len(buttons)):
        for d in range(len(buttons)):
          for e in range(len(buttons)):
            for f in range(len(buttons)):
              print(a,b,c,d,e,f)
          



  
solve('sample.txt')