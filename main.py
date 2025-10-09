from stats import number_of_words, count_character, sorter
import sys 
if len(sys.argv) == 1:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_conents = f.read()
        return file_conents

def main():
    path_to_file = sys.argv[1]
    contents = get_book_text(path_to_file) 
    word_num = number_of_words(contents)
    letter_num = count_character(contents)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_file}...")
    print("----------- Word Count ----------")
    print(f" Found {word_num} total words")
    print("--------- Character Count -------")
    sorter(letter_num)
    print("============= END ===============")
main()
