class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        
        # ignore
        folder = [0, 0, 0]
        for triplet in triplets:
            # ignore triplets with values greater than the target triplet
            valid = True
            for i in range(3):
                if triplet[i] > target[i]: 
                    valid = False
                    break

            if not valid:
                continue
            # fold current triplet into folder.
            folder[0] = max(triplet[0], folder[0])
            folder[1] = max(triplet[1], folder[1])
            folder[2] = max(triplet[2], folder[2])
            if folder == target:
                return True

        return False

                
                