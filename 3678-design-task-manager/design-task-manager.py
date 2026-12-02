import heapq
class TaskManager:

    def __init__(self, tasks: List[List[int]]):
        self.task_priority = {} # task_priority (hash map): taskId -> priority
        self.user_task = {} # user_task (hashmap): taskID -> userID (alternatively userID -> List[taskIDs])
        self.heap = [] # maxheap of (-priority, -taskId, taskId) - smallest negative priority / taskId = highest positive priority/taskId

        for userId, taskId, priority in tasks:
            self.task_priority[taskId] = priority
            self.user_task[taskId] = userId
            heapq.heappush(self.heap, (-priority, -taskId, taskId))

    def add(self, userId: int, taskId: int, priority: int) -> None:
        # add to task_priority
        self.task_priority[taskId] = priority

        # add to user_task
        self.user_task[taskId] = userId

        heapq.heappush(self.heap, (-priority, -taskId, taskId))

    def edit(self, taskId: int, newPriority: int) -> None:
        # use task_priority
        self.task_priority[taskId] = newPriority
        heapq.heappush(self.heap, (-newPriority, -taskId, taskId)) # will ignore old priorities

    def rmv(self, taskId: int) -> None:
        # use task_priority & user_task
        del self.task_priority[taskId]
        del self.user_task[taskId]
        

    def execTop(self) -> int:
        # heap - keep track of the highest priority tasks - can pop off task once excuted
        ## if heap size > 1 (multiple tasks with same priority): check highest taskID 
        ## if heap size = 0: return -1

        while self.heap:
            neg_priority, _, taskId = heapq.heappop(self.heap)
            current_priority = self.task_priority.get(taskId)

            if current_priority is not None and current_priority == -neg_priority:
                userId = self.user_task[taskId]
                self.rmv(taskId)
                return userId
        
        return -1



# Your TaskManager object will be instantiated and called as such:
# obj = TaskManager(tasks)
# obj.add(userId,taskId,priority)
# obj.edit(taskId,newPriority)
# obj.rmv(taskId)
# param_4 = obj.execTop()