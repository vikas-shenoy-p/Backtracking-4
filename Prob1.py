class Solution:
    def expand(self, s: str) -> list[str]:

        #TC - k^n (k=> number of groups, n=avg length of each group) => if N is len of s => k^(N/k) since avg lentgh of each group would be N/k
        #Final TC - k^(N/k)
        groups=[] #backtracking directly on s would mean scanning for '}' every time we hit a '{',
        #so preprocess s into a 2d list of groups once and backtrack on that
        i=0
        while i<len(s):
            
            if s[i]=='{':
                j=i+1
                group=[]
                while s[j]!='}': #till we find }, keep adding to group
                    if s[j]!=',':
                        group.append(s[j])
                    j+=1
                group.sort() #final answer needs strings to be in leicographic order, so once curr group is done sort them -> k groups -> klogk
                groups.append(group)
                i=j+1
            else:
                groups.append(s[i])
                i+=1

        def dfs(idx,path): #choose 1 ele from each group and then go to next, 
            nonlocal res
            #base
            if idx==len(groups):
                res.append(''.join(path)) #''.join() makes new string by default so deepcopy not needed
                return
            
            #logic
            for ch in groups[idx]: #for loop runs within each groups
                #ACTION
                path.append(ch)
                #RECURSE
                dfs(idx+1,path)
                #BACKTRACK
                path.pop()
        res=[]
        dfs(0,[])
        return res



                
