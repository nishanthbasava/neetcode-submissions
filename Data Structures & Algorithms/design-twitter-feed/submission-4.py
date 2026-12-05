'''
1. Clarify Question + Edge Cases
2. Write Tests Before
3. Brute Force vs Proposed w/ Complexity
    Insight on input -> data structure
4. Narrate while coding/tests
5. Finish by restating final time/space complexity
'''
from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.time = 0
        self.follows = defaultdict(set) # followerId -> set(followeeIds)
        self.posts = defaultdict(list)

    def postTweet(self, userId:int, tweetId:int) -> None:
        self.posts[userId].append((self.time, tweetId))
        self.time -= 1

    def getNewsFeed(self, userId:int) -> list[int]:
        heap = []
        people = self.follows[userId] | {userId}

        for p in people:
            if len(self.posts[p]) != 0:
                time, tweet = self.posts[p][-1]
                i = len(self.posts[p]) - 1
                heap.append((time, i, tweet, p))

        heapq.heapify(heap)
        output = []

        while len(output) < 10 and heap:
            _, i, tweet, p = heapq.heappop(heap)
            output.append(tweet)
            
            if i - 1 >= 0:
                time, tweet = self.posts[p][i - 1]
                heapq.heappush(heap, (time, i - 1, tweet, p))

        return output

    def follow(self, followerId:int, followeeId:int) -> None:
        if followerId in self.follows:
            self.follows[followerId].add(followeeId)
        else:
            self.follows[followerId] = {followeeId}

    def unfollow(self, followerId:int, followeeId:int) -> None:
        self.follows.get(followerId, set()).discard(followeeId)

# API Testing
twitter = Twitter()
twitter.postTweet(1, 500)
assert twitter.getNewsFeed(1) == [500], "(1) get news feed with one element"
twitter.postTweet(2, 600)
twitter.follow(1, 2)
assert twitter.getNewsFeed(1) == [600, 500], "(2), get news feed of 1 after following 2"
assert twitter.getNewsFeed(2) == [600], "(3), get news feed of 2 after 1 follows 2"
twitter.unfollow(2, 1)
assert twitter.getNewsFeed(2) == [600], "(4), get news feed of 2 after 2 tries to unfollow 1"
twitter.unfollow(1, 2)
assert twitter.getNewsFeed(1) == [500], "(5), get news feed of 1 after 1 unfollows 2"