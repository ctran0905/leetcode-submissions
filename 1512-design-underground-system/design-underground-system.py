class UndergroundSystem:

    def __init__(self):
        # keep track at where each user checks in
        self.check_in = {} # userId -> List[(t, station name)]

        # keep track of where each user checks out (not needed)
        # self.check_out = {} # userId -> List[(t, station name)]

        # keep track of travel times from station a to station b
        self.travel_times = {} # (startStation, endStation) -> List[[total_travel_times], count of times)]

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        # customer can only be checked into 1 place at once
        if id not in self.check_in:
            self.check_in[id] = (t, stationName)
        

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        # compute and track total travel time from startStation to endStation 
        check_in_time = self.check_in[id][0]
        startStation = self.check_in[id][1]
        check_out_time = t
        endStation = stationName
        total_travel_time = check_out_time - check_in_time

        if (startStation, endStation) in self.travel_times:
            self.travel_times[(startStation, endStation)][0].append(total_travel_time)
            self.travel_times[(startStation, endStation)][1] += 1
        else:
            self.travel_times[(startStation, endStation)] = [[total_travel_time], 1]
        
        del self.check_in[id]

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        return sum(self.travel_times[(startStation, endStation)][0]) / self.travel_times[(startStation, endStation)][1]


# Your UndergroundSystem object will be instantiated and called as such:
# obj = UndergroundSystem()
# obj.checkIn(id,stationName,t)
# obj.checkOut(id,stationName,t)
# param_3 = obj.getAverageTime(startStation,endStation)