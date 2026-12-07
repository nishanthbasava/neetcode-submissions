from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.follows = defaultdict(set)
        self.posts = defaultdict(list)
        self.time = 0

    #O(1) amortized due to dynamic array
    def postTweet(self, userId:int, tweetId:int) -> None:
        self.posts[userId].append((self.time, tweetId))
        self.time += 1

    #O(n), n is the number of accounts the user follows
    # O(n) for heapify, O(10logn) for popping, O(n) for building initial list, thus O(n) overall
    def getNewsFeed(self, userId:int) -> list(int):
        heap = []
        people = self.follows[userId] | {userId}

        for p in people:
            if self.posts[p]:
                i = len(self.posts[p]) - 1
                time, tweetId = self.posts[p][i]
                heap.append((-time, i, tweetId, p))

        heapq.heapify(heap)
        output = []
        while len(output) < 10 and heap:
            _, i, tweetId, p = heapq.heappop(heap)
            output.append(tweetId)
            if i - 1 >= 0:
                time, tweetId = self.posts[p][i - 1]
                heapq.heappush(heap, (-time, i - 1, tweetId, p))

        return output

    # O(1) average case due to hashing collisions (technically also amortized due to dynamic array)
    def follow(self, followerId:int, followeeId:int) -> None:
        self.follows[followerId].add(followeeId)

    # O(1) average case due to hashing collisions (technically also amortized due to dynamic array)
    def unfollow(self, followerId:int, followeeId:int) -> None:
        self.follows[followerId].discard(followeeId)

# API Testing
twitter = Twitter()
assert twitter.getNewsFeed(1) == [], "(1) getting news feed from user with no posts/follows yields empty list"
twitter.postTweet(1, 234)
assert twitter.getNewsFeed(1) == [234], "(2) getting news feed from user with one post yields list with just that post"
twitter.postTweet(2, 456)
assert twitter.getNewsFeed(2) == [456], "(3) getting news feed from user with one post yields list with just that post"
twitter.follow(1, 2)
assert twitter.getNewsFeed(1) == [456, 234], "(4) getting news feed from user after following another user"
assert twitter.getNewsFeed(2) == [456], "(5) getting followed by another user should not change that users news feed"
twitter.unfollow(1, 2)
assert twitter.getNewsFeed(1) == [234], "(6) getting news feed from user after unfollowing returns original list"