class MyHashMap:

    def __init__(self):
        self.keys = []
        self.values = []

    def put(self, key: int, value: int) -> None:
        if key in self.keys:
            key_index = self.keys.index(key)
            self.values[key_index] = value
        else:
            self.keys.append(key)
            self.values.append(value)
            
        
    def get(self, key: int) -> int:
        if key in self.keys:
            key_index = self.keys.index(key)
            return self.values[key_index]
        return -1
        
    def remove(self, key: int) -> None:
        if key in self.keys:
            key_index = self.keys.index(key)
            self.keys.pop(key_index)
            self.values.pop(key_index)
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)