class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        top_sandwich = 0
        front_student = 0
        repeating_counter = 0
        len_students = len(students)
        len_sandwiches = len(sandwiches)

        while len_sandwiches > 0 and repeating_counter < len_students:
            if sandwiches[top_sandwich] == students[front_student]:
                len_sandwiches -= 1
                len_students -= 1
                front_student += 1
                top_sandwich += 1
                repeating_counter = 0
            
            else:
                students.append(students[front_student])
                front_student += 1
                repeating_counter += 1
            
        return len_students
