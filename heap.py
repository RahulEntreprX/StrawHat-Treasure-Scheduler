'''
Python Code to implement a heap with general comparison function
'''
import crewmate
import treasure
class Heap:
    '''
    Class to implement a heap with general comparison function
    '''
    
    def __init__(self, comparison_function, init_array=[]):
        '''
        Arguments:
            comparison_function : function : A function that takes in two arguments and returns a boolean value
            init_array : List[Any] : The initial array to be inserted into the heap
        Returns:
            None
        Description:
            Initializes a heap with a comparison function
            Details of Comparison Function:
                The comparison function should take in two arguments and return a boolean value
                If the comparison function returns True, it means that the first argument is to be considered smaller than the second argument
                If the comparison function returns False, it means that the first argument is to be considered greater than or equal to the second argument
        Time Complexity:
            O(n) where n is the number of elements in init_array
        '''
        
        # Write your code here
        self.compare = comparison_function
        self.heap = init_array
        for i in reversed(range(len(self.heap)//2)):
            self.heapify_down(i)

    def is_empty(self):
        return len(self.heap)==0
        
    def insert(self, value):
        '''
        Arguments:
            value : Any : The value to be inserted into the heap
        Returns:
            None
        Description:
            Inserts a value into the heap
        Time Complexity:
            O(log(n)) where n is the number of elements currently in the heap
        '''
        
        # Write your code here
        self.heap.append(value)
        self.heapify_up(len(self.heap)-1)
    
    def extract(self):
        '''
        Arguments:
            None
        Returns:
            Any : The value extracted from the top of heap
        Description:
            Extracts the value from the top of heap, i.e. removes it from heap
        Time Complexity:
            O(log(n)) where n is the number of elements currently in the heap
        '''
        
        # Write your code here
        if self.is_empty():
            return None
        top_ele = self.heap[0]
        self.heap[0]=self.heap[-1]
        self.heap.pop()
        self.heapify_down(0)
        return top_ele
    
    def get_element(self):
        return self.heap
    
    def get_length(self):
        return len(self.heap)
    
    def top(self):
        '''
        Arguments:
            None
        Returns:
            Any : The value at the top of heap
        Description:
            Returns the value at the top of heap
        Time Complexity:
            O(1)
        '''
        
        # Write your code here
        if len(self.heap)==0:
            return treasure.Treasure(0,0,0)
        return self.heap[0]
    
    def parent(self, i):
        return (i-1)//2
        
    def left_child(self,index):
        return 2*index+1
    def right_child(self,index):
        return 2*index +2 
        
    def heapify_up(self, index):
        if index==0:
            return
        else:
            parent=self.parent(index)
            if self.compare(self.heap[index], self.heap[parent]):
                self.heap[index], self.heap[parent]=self.heap[parent],self.heap[index]
                index=parent
                self.heapify_up(index)
                
    def heapify_down(self,index):
        left=self.left_child(index)
        right=self.right_child(index)
        small=index
        
        if (left<len(self.heap)) and self.compare(self.heap[left], self.heap[small]):
            small=left
        
        if (right<len(self.heap)) and self.compare(self.heap[right], self.heap[small]):
            small=right
        
        if small!=index:
            self.heap[index],self.heap[small]=self.heap[small],self.heap[index]
            self.heapify_down(small)
    # You can add more functions if you want to

    def print_heap(self):
        print(self.heap)

    def print_time(self):
        for n in self.heap:
            return (n.get_time())




# c = crewmate.CrewMate(2)
# he = Heap(lambda x,y : x.load - x.cur_time + x.t.top().arrival_time < y.load - y.cur_time + y.t.top().arrival_time, [])
# c.t.treasure_add(101, 5, 2)
# c.curr_time = 3

# d = crewmate.CrewMate(3)
# d.t.treasure_add(102, 3, 3)
# d.curr_time = 3

# print(he.top())
