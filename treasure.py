'''
    Python file to implement the Treasure class
'''

class Treasure:
    '''
    Class to implement a treasure
    '''
    
    def __init__(self, id, size, arrival_time):
        '''
        Arguments:
            id : int : The id of the treasure (unique positive integer for each treasure)
            size : int : The size of the treasure (positive integer)
            arrival_time : int : The arrival time of the treasure (non-negative integer)
        Returns:
            None
        Description:
            Initializes the treasure
        '''
        
        # DO NOT EDIT THE __init__ method
        self.id = id
        self.size = size
        self.remain_size = size
        self.arrival_time = arrival_time
        self.completion_time = None
    
    # You can add more methods if required

    def update_remain_size(self, curr_time):
        self.remain_size = self.size - (curr_time - self.arrival_time)
        print(f"Size : {self.size}, Current_Time : {curr_time}, Arrival_time : {self.arrival_time}, Remain_size : {self.remain_size}")
        if self.remain_size<=0:
            self.completion_time = curr_time + self.remain_size 
            #print(self.completion_time)
            self.remain_size =0 

    def p_main(self,cur_time):
        wait_time=cur_time - self.arrival_time
        return wait_time-self.remain_size

    def priority(self,cur_time):
        # self.update_remain_size(cur_time)
        if self.remain_size<=0:
            return (float('inf'), self.id)
        return (-1*self.p_main(cur_time), self.id)
    
    def __str__(self):
        return f"Treasure(ID : {self.id}, Size : {self.size}, Arrival time : {self.arrival_time})"
    
    def get_time(self):
        return self.arrival_time
    

    def __repr__(self):
        return self.__str__()


# x = Treasure(101,5,1)
# print(x.priority(2))
# print(x)