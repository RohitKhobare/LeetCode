class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0
        
        while i < n:
            if hamsters[i] == 'H':
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    # Skipping i + 2 is safe because if hamsters[i + 2] == 'H',
                    # it is already fed by the bucket we just placed at i + 1.
                    i += 3
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                else:
                    return -1
            else:
                i += 1
                
        return buckets
