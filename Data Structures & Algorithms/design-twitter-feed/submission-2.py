import heapq

class Twitter:

    def __init__(self):
        self.posts = {} # userId -> []
        self.follows = {} # followerId -> set()
        self.time = 0

    # O(1)
    def postTweet(self, userId:int, tweetId:int) -> None:
        if userId in self.posts:
            self.posts[userId].append((self.time, tweetId))
        else:
            self.posts[userId] = [(self.time, tweetId)]
        self.time += 1
        
    # O(n), n is number of accounts a user follows
    def getNewsFeed(self, userId:int) -> list[int]:
        people = self.follows.get(userId, set()) | {userId}
        heap = []

        for pid in people:
            if pid in self.posts:
                i = len(self.posts[pid]) - 1
                time, tweetId = self.posts[pid][i]
                heap.append((-time, tweetId, pid, i - 1))
        heapq.heapify(heap)

        output = []
        while len(output) < 10 and heap:
            _, tweetId, pid, i = heapq.heappop(heap)
            output.append(tweetId)
            if i >= 0:
                time, tweetId = self.posts[pid][i]
                heapq.heappush(heap, (-time, tweetId, pid, i - 1))
        
        return output

    # O(1)
    def follow(self, followerId:int, followeeId:int) -> None:
        if followerId in self.follows:
            self.follows[followerId].add(followeeId)
        else:
            self.follows[followerId] = {followeeId}
    
    # O(1)
    def unfollow(self, followerId:int, followeeId:int) -> None:
        if followerId in self.follows:
            self.follows[followerId].discard(followeeId)