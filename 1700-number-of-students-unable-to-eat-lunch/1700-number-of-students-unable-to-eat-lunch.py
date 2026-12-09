class Solution(object):
    def countStudents(self, students, sandwiches):

        count=[students.count(0),students.count(1)]
        for s in sandwiches:
            
            if count[s]==0:
                
                return count[0]+count[1]
            count[s]-=1
        return 0
    
        """
        
        :type students: List[int]
        :type sandwiches: List[int]
        :rtype: int
        """
        