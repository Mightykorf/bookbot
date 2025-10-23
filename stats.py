
def get_num_words(file_path):
    with open(file_path) as f:
        fulltext = f.read()
    split_text = fulltext.split()
    num_words = len(split_text)
    output = f"Found {num_words} total words"

    return output

def count_characters(file_path):
    alphabet = {}
    with open(file_path) as f:
        fulltext = f.read()
        lowercase = fulltext.lower()

    for i in range(0,len(lowercase)):
        
        if lowercase[i] in alphabet:
            alphabet[lowercase[i]] += 1
        else:
            alphabet[lowercase[i]] = 1
   
    return alphabet


def sorted_char(unsorted):
    list = []
    alpha_only = []
    for i in unsorted:
        x = {}
        x["char"] = i
        x["num"] = unsorted[i]
        list.append(x)

    for x in list:
        character = x
        
        if character["char"].isalpha():
            alpha_only.append(x)
            
        
    def sort_on(items):
        return items["num"]
    
    alpha_only.sort(reverse=True, key=sort_on)
    
    return alpha_only

    # def parse_book():
