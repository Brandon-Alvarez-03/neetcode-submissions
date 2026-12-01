from typing import List, Dict

def create_dict(name: str, age: int) -> Dict[str, int]:
    name_n_age = {}
    name_n_age[name] = age
    return name_n_age

def list_to_dict(words: List[str]) -> Dict[str, int]:
    converted_dict = {}
    for index, item in enumerate(words):
        converted_dict[item] = index
    return converted_dict



# don't modify code below this line
print(create_dict("Alice", 25))
print(create_dict("Jane", 35))
print(create_dict("Joe", 45))

print(list_to_dict(["Alice", "Jane", "Joe"]))
print(list_to_dict(["Apple", "Banana", "Watermelon", "Pineapple"]))
