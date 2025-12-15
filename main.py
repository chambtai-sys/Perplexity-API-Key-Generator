import random
import string

def generate_key(length=32):
  """Generates a random API key."""
  chars = string.ascii_letters + string.digits
  random_string = "".join(random.choice(chars) for _ in range(length))
  return f"pplx-{random_string}"

if __name__ == "__main__":
  api_key = generate_key()
  print(api_key)
