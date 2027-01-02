class TimeMap:
    def __init__(self):
        self.mydict = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mydict[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        values = self.mydict.get(key,[])
        left = 0
        right = len(values)-1
        result = ""
        while left<=right:
            mid = left + (right-left)//2
            mid_time, mid_val = values[mid]
            if mid_time>timestamp: right = mid-1
            else: 
                result = mid_val
                left = mid+1

        return result
