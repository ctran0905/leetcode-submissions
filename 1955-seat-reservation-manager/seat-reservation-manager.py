import heapq

class SeatManager:

    def __init__(self, n: int):
        # want to keep track of each seat and whether it's reserved or unreserved
        self.seats = {} # seat number -> 0 (unreserved/available) or 1 (reserved)

        for i in range(1, n+1):
            self.seats[i] = 0 # initially all unreserved / available

        # want to keep track of the smallest-numbered unreserved seat
        # self.heap = heapq.heapify(list(self.seats.keys())) - heapify() returns None
        self.heap = list(self.seats.keys())
        heapq.heapify(self.heap)


    def reserve(self) -> int:
        smallest_unreserved = heapq.heappop(self.heap)
        self.seats[smallest_unreserved] = 1 # mark as reserved
        return smallest_unreserved

    def unreserve(self, seatNumber: int) -> None:
        self.seats[seatNumber] = 0
        heapq.heappush(self.heap, seatNumber)
        


# Your SeatManager object will be instantiated and called as such:
# obj = SeatManager(n)
# param_1 = obj.reserve()
# obj.unreserve(seatNumber)