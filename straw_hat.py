'''
    This file contains the class definition for the StrawHat class.
'''

import crewmate
import heap
import treasure

class StrawHatTreasury:
    '''
    Class to implement the StrawHat Crew Treasury
    '''
    
    def __init__(self, m):
        '''
        Arguments:
            m : int : Number of Crew Mates (positive integer)
        Returns:
            None
        Description:
            Initializes the StrawHat
        Time Complexity:
            O(m)
        '''
        
        # Write your code here
        self.m=m
        self.cur_time=0
        #self.treasure_heap = heap.Heap(lambda x,y: x.priority(self.cur_time)<y.priority(self.cur_time))
        self.crewmate_heap = heap.Heap(
            lambda x, y: (x.load - self.cur_time + x.t.top().arrival_time if x.load - self.cur_time + x.t.top().arrival_time > 0 else 0) <
                         (y.load - self.cur_time + y.t.top().arrival_time if y.load - self.cur_time + y.t.top().arrival_time > 0 else 0)
        )
        # comp = lambda a,b : a.arrival_time < b.arrival_time
        # self.treasure_heap = heap.Heap(comp, [])

    
        for i in range(1,m+1):
            crew_obj = crewmate.CrewMate(i,0)
            self.crewmate_heap.insert(crew_obj)
    
    
    def add_treasure(self, treasure):
        '''
        Arguments:
            treasure : Treasure : The treasure to be added to the treasury
        Returns:
            None
        Description:
            Adds the treasure to the treasury
        Time Complexity:
            O(log(m) + log(n)) where
                m : Number of Crew Mates
                n : Number of Treasures
        '''
        
        # Write your code here
        # self.treasure_heap.append(treasure.arrival_time)
        # self.treasure_heap.sort()
        self.cur_time = treasure.arrival_time

        # self.treasure_heap.insert(treasure)

        for crew_mate in self.crewmate_heap.get_element():
            crew_mate.cur_time = self.cur_time
        
        x = self.crewmate_heap.top()
        top_tres = x.t.top()
        top_tres.update_remain_size(self.cur_time)
        x = self.crewmate_heap.top()
        x.treasure_add(treasure)

        # top_tres = x.t.top()
        # #top_tres.update_remain_size(self.cur_time)
        # print(top_tres.remain_size)

        print(f"Treasure heap inside CrewMate {x.index} with load {x.load}")
        (x.t.print_heap())
        self.crewmate_heap.extract()
        self.crewmate_heap.insert(x)

        for crew_mate in self.crewmate_heap.get_element():
            if len(crew_mate.t.heap) > 0:
                top_tres = crew_mate.t.top()
                top_tres.update_remain_size(self.cur_time)

                # if top_tres.remain_size <= 0:
                #     crew_mate.completion = self.cur_time + top_tres.remain_size
                #     top_tres.remain_size = 0

        

        s  = (self.crewmate_heap.top())
        # print("Top most CrewMate Now :: ")
        # print(s)
        print("***********************************")
        #self.crewmate_heap.heapify_up(len(self.crewmate_heap)-1)


    def process(self):
        l = []
        for cr in self.crewmate_heap.get_element():
            # print(cr)
            tre = cr.t
            x= self.cur_time
            # print(x)
            while not tre.is_empty():
                t = tre.top()
                #print(t)
                x += t.remain_size

                if t.completion_time is None:
                    t.completion_time = x  # Assign the value of x to completion_time

                print(f"Processed Treasure {t.id}, Completion time : {t.completion_time}")
                l.append((t.id, t.completion_time))
                tre.extract()
            
        l.sort()
        #print(l)
        return l


    
        

    # def process(self):

    #     for cr in self.crewmate_heap.get_element():
    #         tre = cr.t
    #         print(tre)
    #         print(cr.index)

    #         if tre.is_empty():
    #             print(f"CrewMate {cr.index} has no treasures")

    #             continue

    #         t = tre.top()
    #         x = t.size + t.arrival_time
    #         stored_next = t.arrival_time
    #         t.completion_time = x
    #         print(f"Processed Treasure {t.id}, Completion time : {t.completion_time}")
    #         tre.extract()
    #         fl = False


            
    #         while not tre.is_empty():
                
    #             t = tre.top()
    #             print(f"Top most arrival time : {t.arrival_time}, size : {t.size}")
    #             if t.completion_time is None and not fl:
    #                 se = stored_next-t.arrival_time
    #                 to_add = x + se
    #                 t.completion_time = se
    #                 print(f"Processed Treasure {t.id}, Completion time : {t.completion_time}")

    #             if t.completion_time is not None:
    #                 fl = True
                
    #             if t.completion_time is 
    #             tre.extract()

    #             print(f"All treasures processed for CrewMate{cr.index}")
                    

    def print_treasure(self):
        print(self.treasure_heap.print_heap())
        
    def get_completion_time(self):
        '''
        Arguments:
            None
        Returns:
            List[Treasure] : List of treasures in the order of their completion after updating Treasure.completion_time
        Description:
            Returns all the treasure after processing them
        Time Complexity:
            O(n(log(m) + log(n))) where
                m : Number of Crew Mates
                n : Number of Treasures
        '''
        
        # Write your code here
        return self.process()
    
    # You can add more methods if required

    def print_crewmate(self):

        n = self.crewmate_heap.get_element()

        for t in n:
            print(t)


x = StrawHatTreasury(2)
t1 = treasure.Treasure(1,4,0)
t2 = treasure.Treasure(2,7,1)
t3 = treasure.Treasure(3,2,20)
t4 = treasure.Treasure(4,3,21)

x.add_treasure(t1)
x.add_treasure(t2)
x.add_treasure(t3)
x.add_treasure(t4)


for i in x.crewmate_heap.get_element():
    i.print_treasure()
# x.process()
print(x.get_completion_time())
