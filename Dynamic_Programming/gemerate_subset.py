total_subsets = []

def generate_subset(nums, subset, i):
    if i == len(nums):
        # end of the array consider the subset
        total_subsets.append(subset[:]) # always use the slice because in python list are pass by reference
        return

    # conside the 

    