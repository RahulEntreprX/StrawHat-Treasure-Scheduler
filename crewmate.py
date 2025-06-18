'''
    Python file to implement the class CrewMate
'''
import heap
import treasure
class CrewMate:
    '''
    Class to implement a crewmate
    '''
    
    def __init__(self,index, cur_time):
        '''
        Arguments:
            None
        Returns:
            None
        Description:
            Initializes the crewmate
        '''
        
        # Write your code here
        self.index = index
        self.load = 0
        self.cur_time = cur_time
        self.t = heap.Heap(lambda x,y : x.priority(self.cur_time)<y.priority(self.cur_time),[])
        
    
    # Add more methods if required

    def length(self):
        return self.t.get_length()

    def __str__(self):
        return f"CrewMate(ID : {self.index}, Load : {self.load}, Current time : {self.cur_time})"
    
    def __repr__(self):
        return self.__str__()

    def upd_load(self, size):
        self.load += size

    def print_load(self):
        return self.load

    def upd_time(self):
        self.cur_time+=1

    def print_time(self):
        return self.cur_time
    
    def processing(self):
        if self.t.size()>0:
            top_tre = self.t.top()
            print(top_tre)
        else:
            print("No treasures to process")

    def treasure_add(self, te):
        self.t.insert(te)
        self.upd_load(te.size)

    def print_treasure(self):
        n = self.t.get_element()

        for tre in n:
            print(f"Completion time : {tre.completion_time}, Remain :{tre.remain_size}", end= " ")
        print()


    # def process_treasure(self, treasure):
    #     treasure.priority(self.cur_time)
    #     self.upd_time()
        
    #     self.t.insert(treasure)
    #     self.upd_load(treasure.size)



