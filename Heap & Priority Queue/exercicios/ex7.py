# Design Twitter
from heapq import *
class Twitter:

    def __init__(self):
        self.tweets={}   
        self.users={}
        self.time=0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.setdefault(userId,[])
        self.tweets[userId].append((self.time,tweetId))
        self.time-=1

    def getNewsFeed(self, userId: int) -> List[int]:
        tweets=[]
        if userId not in self.tweets:
            self.tweets[userId]=[]
        if userId not in self.users:
            self.users[userId]={'followed':set(),'followers':set()}
        for followed in self.users[userId]['followed']:
            for i in range(1,11):
                if i>len(self.tweets[followed]):
                    break
                heappush(tweets,self.tweets[followed][-i])

        for i in range(1,11):
            if i>len(self.tweets[userId]):
                break
            heappush(tweets,self.tweets[userId][-i])
        ans=[]
        for _ in range(10):
            if len(tweets)==0:
                return ans
            ans.append(heappop(tweets)[1])
        return ans

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId==followeeId:
            return 
        self.users.setdefault(followerId,{'followers':set(), 'followed': set()})
        self.users.setdefault(followeeId,{'followers':set(), 'followed': set()})
        self.tweets.setdefault(followeeId,[])
        self.users[followeeId]['followers'].add(followerId)
        self.users[followerId]['followed'].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId==followeeId:
            return
        elif followeeId not in self.users[followerId]['followed']:
            return
        self.users[followeeId]['followers'].remove(followerId)
        self.users[followerId]['followed'].remove(followeeId)
