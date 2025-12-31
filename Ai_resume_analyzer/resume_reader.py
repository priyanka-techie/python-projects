def read_resume(filename):
  with open(filename,"r") as file:
    return file.read().lower()