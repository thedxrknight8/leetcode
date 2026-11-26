class SnapshotArray:
    # just have the last one be the array most recent,
    # and if you want to modify a particular snapshot, then you can do that

    def __init__(self, length: int):
        self.snapshots = [[] for _ in range(length)]
        self.snap_id = 0
    
    def set(self, index: int, val: int) -> None:
        if self.snapshots and self.snapshots[index] and self.snapshots[index][-1][0] == self.snap_id:
            self.snapshots[index].pop()
        self.snapshots[index].append((self.snap_id, val))

    def snap(self) -> int:
        self.snap_id += 1
        return self.snap_id - 1
        
    def get(self, index: int, snap_id: int) -> int:
        # use binary search to search for max(snap_id) <= self.snap_id
        # for just the index at that value
        if len(self.snapshots[index]) == 0:
            return 0

        left = 0
        right = len(self.snapshots[index]) - 1
        candidate = 0

        while left <= right:
            mid = (left + right) // 2
            if self.snapshots[index][mid][0] == snap_id:
                return self.snapshots[index][mid][1]
            elif self.snapshots[index][mid][0] < snap_id:
                candidate = self.snapshots[index][mid][1]
                left = mid + 1
            else:
                right = mid - 1
        
        return candidate


# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)