# heap is the complete binary tree where it main the smallest elment as the root in min heap and largest element at the root for the max heap we can implement using the binary tree with certain specification


# I am implementing with the help of the binary tree
"""
class BinaryTree:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None

class MinHeap:
    def __init__(self):
        self.root = None

    def is_empty(self):
        if self.root is None:
            return True
        return False

    def add(self,data):
        # adding to the left if emtpy
        if self.is_empty():
            self.root = BinaryTree(data)
            return None
        # adding to the left or right of the subtree
        if not self.root.left:
            self.root.left = BinaryTree(data)
            return
        elif not self.root.right:
            self.root.right = BinaryTree(data)
            return
        self.add(self,)
"""
# trying to implement the heap with array
class MinHeap:
    def __init__(self):
        self.heap = []
        self.idx = -1

    # for any value i parent is i//2
    def parent(self,child_idx):
        return (child_idx-1)//2

    def left(self,parent_idx):
        return 2*parent_idx+1

    def right(self,parent_idx):
        return 2*parent_idx+2

    def is_empty(self):
        return self.idx < 0

    def peek(self):
        if self.is_empty():
            raise IndexError("No element to show up..")
        return self.heap[0]

    def swap(self,i,j):
        self.heap[i],self.heap[j] = self.heap[j],self.heap[i]

    def heapifyup(self,child_idx):
        # recurcevily checking that parent is less then the child if yes then swap
        # now getting the root element if root is less then swap
        parent_idx = self.parent(child_idx)
        if parent_idx < 0: return

        if self.heap[parent_idx] > self.heap[child_idx]:
            self.swap(parent_idx,child_idx)
            self.heapifyup(parent_idx)

    def heapifydown(self,parent_idx):
        # find the smallest child element among the left and right
        left_child_idx = self.left(parent_idx)
        right_child_idx = self.right(parent_idx)
        smaler_child_idx = parent_idx

        # now checking that left and right child in range or not
        if (left_child_idx <= self.idx) and (self.heap[left_child_idx] < self.heap[smaler_child_idx]):
            smaler_child_idx = left_child_idx

        if (right_child_idx <= self.idx) and (self.heap[right_child_idx] < self.heap[smaler_child_idx]):
            smaler_child_idx = right_child_idx

        if smaler_child_idx != parent_idx: # means one of the child is less then the parent then swap
            self.swap(parent_idx,smaler_child_idx)
            # now the new parent is the smaler_child_idx
            self.heapifydown(smaler_child_idx)




    def append(self,num):
        # inserting at the end becuase the list is dynamic in nature we does not worry about the space
        
        self.heap.append(num)
        self.idx += 1
        # now try heapify up 
        self.heapifyup(self.idx)

    def remove(self):
        # return the top element
        if self.is_empty():
            raise IndexError("No element to remove index out of range")
        min_val = self.peek()
        last_val = self.heap.pop()
        
        self.idx -= 1
        # now check that it became empty if yes then not need to worry about
        if self.idx < 0: return min_val

        # now move the last index value at the front
        self.heap[0] = last_val
        self.heapifydown(0)
        return min_val



    def display(self):
        if self.idx < 0:
            print("heap is empty")
            return
        print("[",end="")
        for i in range(self.idx):
            print(self.heap[i],end=", ")
        print(self.heap[self.idx],end="")
        print("]")


min_heap = MinHeap()
min_heap.append(1)
min_heap.append(3)
min_heap.append(4)
min_heap.append(5)
min_heap.append(6)
min_heap.display()
min_heap.append(0)
min_heap.display()
print("Min element : ",min_heap.remove())
min_heap.display()
print("Min element : ",min_heap.remove())
min_heap.display()
print("Min element : ",min_heap.remove())
min_heap.display()
print("Min element : ",min_heap.remove())
min_heap.display()
print("Min element : ",min_heap.remove())
min_heap.display()
print("Min element : ",min_heap.remove())

        



