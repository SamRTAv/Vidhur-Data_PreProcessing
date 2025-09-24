def remove_timestamp(path):
  with open(f"{path}", "r") as f:
      content = f.read()

  # print(content[:200])
  cleaned = []
  new = 1
  old =0
  for i,character in enumerate(content):
    if(character == "\n"):
      new = i
      cleaned.append(content[old:new])
      old = new + 14
  
  with open(f"{path}", "w") as f:
    f.write(cleaned)


path = ""
remove_timestamp(path)
