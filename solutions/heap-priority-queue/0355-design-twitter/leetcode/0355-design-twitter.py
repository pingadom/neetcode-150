from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.followers = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        res = []
        heap = []

        self.followers[userId].add(userId)

        for user in self.followers[userId]:
            if self.tweets[user]:
                index = len(self.tweets[user]) - 1
                time, tweetId = self.tweets[user][index]

                heap.append((-time, tweetId, user, index))

        heapq.heapify(heap)

        while heap and len(res) < 10:
            time, tweetId, user, index = heapq.heappop(heap)
            res.append(tweetId)

            if index > 0:
                index -= 1
                time, tweetId = self.tweets[user][index]

                heapq.heappush(
                    heap, (-time, tweetId, user, index)
                )

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followers[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followers[followerId].discard(followeeId)