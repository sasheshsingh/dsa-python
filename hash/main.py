from typing import Optional, Any


class Hash:
    def __init__(self):
        self.data_map  = [None] * 7

    def __hash(self, key) -> int:
        my_hash = 0
        for char in key:
            my_hash = (my_hash + (ord(char) * 23)) % len(self.data_map)
        return my_hash

    def print_hash(self):
        for key, val in enumerate(self.data_map):
            print(key, ": ", val)

    def set_item(self, key, val):
        h_key = self.__hash(key)
        if not self.data_map[h_key]:
            self.data_map[h_key] = [[key, val]]
        else:
            self.data_map[h_key].append([key, val])

    def get_item(self, key) -> Optional[Any]:
        index = self.__hash(key)
        if self.data_map[index]:
            for i in range(len(self.data_map[index])):
                if self.data_map[index][i][0] == key:
                    return self.data_map[index][i][1]
        return None

    def keys(self):
        keys = []
        for i in range(len(self.data_map)):
            if not self.data_map[i]:
                continue
            for j in range(len(self.data_map[i])):
                keys.append(self.data_map[i][j][0])
        return keys

hash = Hash()
hash.set_item("car", 4)

hash.set_item("bike", 2)
hash.set_item("scooter", 2)
hash.set_item("cycle", 9)
hash.print_hash()

print("get item on car: ", hash.get_item("car"))

print("Keys: ", hash.keys())