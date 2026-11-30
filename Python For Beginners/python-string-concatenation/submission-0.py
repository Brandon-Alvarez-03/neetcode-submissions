def concatenate(s1: str, s2: str) -> str:
    if len(f"{s1}{s2}") > 10:
        return "Too long!"
    return f"{s1}{s2}"




# do not modify below this line
print(concatenate("He", "llo"))
print(concatenate("Hello ", "world!"))
print(concatenate("Length", "of10"))
