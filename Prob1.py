
from collections import deque

class Solution:
    def findMinDistance(self, h: int, w: int, n: int) -> int:
        grid=[[-1 for _ in range(w)] for _ in range(h)] #-1 = empty lot, 0 = building
        res=float('inf')


        #Exhastively place buildings (This is N-QUEENS but can place on same row too) and once all buildings are done calculcate the distance (this is 01 MATRIX)
        #TC - C(h*w, n) ways to place n buildings (similar to 10 sots, need to place 3 books => 10C3) and one BFS of h*w cells for each
        #=> O(C(h*w, n) * h*w)
        #SC - O(h*w) for grid, visited and the queue, plus O(n) recursion depth

        def bfs(): #01 Matrix problem - all 0s are 0th level, neighbour as 1st level and so on
            nonlocal res
            q=deque()
            visited=[[False for _ in range(w)] for _ in range(h)]
            dirs=[[0,1],[0,-1],[1,0],[-1,0]]
            for i in range(h): #multi-source: start from every building
                for j in range(w):
                    if grid[i][j]==0:
                        q.append((i,j))
                        visited[i][j]=True
            dist=0
            while q:
                size=len(q)
                for _ in range(size): #one level = one more unit of distance
                    r,c=q.popleft()
                    for d in dirs:
                        nr=r+d[0]
                        nc=c+d[1]
                        if 0<=nr<h and 0<=nc<w and not visited[nr][nc]:
                            q.append((nr,nc))
                            visited[nr][nc]=True
                dist+=1
            res=min(res,dist-1) #dist counts one level too many (the last level adds nothing new), so -1
 
        def backtrack(n,pivot): #This is similar to N-queens but here you can place on same row too, so harder than N-queens
            #base
            if n==0: #all buildings placed
                bfs()
                return
            #logic
            for i in range(pivot,h*w): #only pick cells after the last placed one
                r=i//w #cells are numbered 0..h*w-1 (2D grid as 1D), convert the number back to row and col
                c=i%w
                #action
                grid[r][c]=0 #place building
                #recurse
                backtrack(n-1,i+1) #go to placement of next building
                #backtrack
                grid[r][c]=-1 #once done, remove the placed building

        backtrack(n,0)
        return res
