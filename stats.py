def sort_on(dict_list):
    return dict_list["num"]

def number_of_words(contents):
    count_words = len(contents.split())
    return count_words

def count_character(contents):
    char_sets = {}
    contents = contents.lower()
    for letters in contents:  
        if letters in char_sets:
            char_sets[letters] += 1
        else:
            char_sets[letters] = 1             
    return char_sets

def sorter(letter_num):
    dict_list = []
    for letters in letter_num:    
        dict_to_add = {
            "char": letters,
            "num": letter_num[letters]
             }
        dict_list.append(dict_to_add)  
    dict_list.sort(reverse=True, key=sort_on)  
    for letter in dict_list: 
         if letter["char"].isalpha():
            char = letter["char"]
            num = letter["num"]
        
            print(f"{char}: {num}")
