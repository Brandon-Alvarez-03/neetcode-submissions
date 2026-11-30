def remove_fourth_character(word: str) -> str:
    sub1 = word[:3]
    sub2 = word[4:]
    return sub1 + sub2


# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
