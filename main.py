with open("story.txt", "r") as file:
    content = file.read()

words_list = content.split()

word_count = len(words_list)

with open("wordcount.txt", "w") as file:
    file.write(f"The total number of words in story.txt is {word_count}.")

print("Word count has been successfully written to wordcount.txt")
