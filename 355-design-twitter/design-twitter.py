from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.users = defaultdict(set) # followerId -> set of followeeId
        self.tweets = defaultdict(list) # userId -> list of (timestamp, tweetId)
        self.timestamp = 1


    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.timestamp, tweetId))
        self.timestamp += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        recent_tweets = list(self.tweets[userId]) # tweets of the user (timestamp, tweetId)
    
        following = self.users[userId]

        if following is not None:
            for user in following:
                recent_tweets.extend(self.tweets[user])

        top_10 = heapq.nlargest(10, recent_tweets, key=lambda item: item[0]) # compares items by item[0] (timestamp)
        return [tweet_id for _, tweet_id in top_10]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.users[followerId].add(followeeId) 

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.users[followerId].discard(followeeId)


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)