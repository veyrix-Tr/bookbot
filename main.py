import sys
from stats import get_num_words, get_char_count, get_sorted_char_list

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
  if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
      
  file_path = sys.argv[1]
  
  text = get_book_text(file_path)
  num_words = get_num_words(text)
  print(f"Found {num_words} total words")

  char_count = get_char_count(text)
  sorted_chars = get_sorted_char_list(char_count)
      
  for item in sorted_chars:
    print(f"{item['char']}: {item['num']}")
      
  sys.exit(0)

main()