class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        remaining_students = len(students)
        counter_students = {1: 0, 0: 0}
        for s in students:
            counter_students[s] += 1
        
        for s in sandwiches:
            if counter_students[s] > 0:
                remaining_students -= 1
                counter_students[s] -= 1
            else:
                break
        
        return remaining_students
        