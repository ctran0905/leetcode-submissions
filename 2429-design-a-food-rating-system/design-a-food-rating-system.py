import heapq

class FoodRatings:

    def __init__(self, foods: list[str], cuisines: list[str], ratings: list[int]):
        self.food_ratings = {} # foodName (str) -> rating (int)
        self.cuisine_foods = {} # foodName -> cuisine
        self.cuisine_heaps = {} # cuisine -> list[(int, str)]

        for i in range(len(foods)):
            food_name = foods[i]
            cuisine_type = cuisines[i]
            rating = ratings[i]

            self.food_ratings[food_name] = rating
            self.cuisine_foods[food_name] = cuisine_type

            if cuisine_type not in self.cuisine_heaps:
                self.cuisine_heaps[cuisine_type] = []
            self.cuisine_heaps[cuisine_type].append((-rating, food_name))

        for heap in self.cuisine_heaps.values():
            heapq.heapify(heap) # heapify each heap

        
    def changeRating(self, food: str, newRating: int) -> None:
        # access food item, change rating
        self.food_ratings[food] = newRating

        # update heap for the cuisine that food is under
        cuisine = self.cuisine_foods[food]

        current_heap = self.cuisine_heaps[cuisine]
        heapq.heappush(current_heap, (-newRating, food))

    def highestRated(self, cuisine: str) -> str:
        # access a cuisine, get back all the food names + ratings for each cuisine
        heap = self.cuisine_heaps[cuisine]

        while heap:
            neg_rating, food_name = heap[0]
            if -neg_rating != self.food_ratings[food_name]:
                heapq.heappop(heap)
            else:
                return food_name
        


# Your FoodRatings object will be instantiated and called as such:
# obj = FoodRatings(foods, cuisines, ratings)
# obj.changeRating(food,newRating)
# param_2 = obj.highestRated(cuisine)