
path = "networks/attacks/Aircrack-ng/passwords.txt"
def get_list(path=path):
    try:
        with open(path,"r",encoding="latin-1", errors="ignore") as file:
            passwords = file.read().split("\n")
            print(len(passwords))
            return passwords
    except FileNotFoundError:
        print(f"Error: Password list file '{path}' not found.")
    return []

def save_list(passwords, path=path):
    try:
        with open(path, "w") as file:
            file.write("\n".join(passwords))
    except Exception as e:
        print(f"Error saving password list to '{path}': {e}")

def merge_lists(path1, path2):
    """
    Merges two lists into one, removing duplicates while preserving order.
    """
    list = get_list(path1) + get_list(path2)
    seen = set()
    merged_list = []
    for item in list:
        item = item.strip() 
        if item not in seen:
            seen.add(item)
            merged_list.append(item)
    return merged_list




if __name__ == "__main__":
    merged = merge_lists(path, "C:\\Users\\hyani\\Downloads\\password.txt")
    save_list(merged, path)
    print(len(merged))