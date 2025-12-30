def get_num_words(text):
  return len(text.split())

def get_char_count(text):
  text = text.lower()
  char_count = {}
  for char in text:
    if char.isalpha():
      if char in char_count:
        char_count[char] += 1
      else:
        char_count[char] = 1
  return char_count

def sort_on(dict_item):
    return dict_item["num"]

def get_sorted_char_list(char_count):
    char_list = [{"char": char, "num": count} for char, count in char_count.items()]
    char_list.sort(reverse=True, key=sort_on)
    return char_list