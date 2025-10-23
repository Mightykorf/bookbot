
def main():
    import sys
    from stats import get_num_words
    from stats import count_characters
    from stats import sorted_char
    count = len(sys.argv)
    try:
        #count == 2
        path = sys.argv[1]
    except:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

     
    path = sys.argv[1]
    wordcount = get_num_words(path)
    char_counts = count_characters(path)
    actually_sorted = sorted_char(char_counts)
    
    print(wordcount)
    for i in actually_sorted:
        x = f"{i["char"]}: {i["num"]}"
        print(x)
        
    
main()