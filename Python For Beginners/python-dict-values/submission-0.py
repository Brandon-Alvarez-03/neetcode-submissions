from typing import Dict, List

def get_dict_values(age_dict: Dict[str, int]) -> List[int]:
    ages_only = list()
    for age in age_dict.values():
        ages_only += [age]
    return ages_only

# do not modify below this line
print(get_dict_values({"Alice": 25, "Bob": 30, "Charlie": 35}))
print(get_dict_values({"Alice": 25, "Bob": 30, "Charlie": 35, "David": 40}))
