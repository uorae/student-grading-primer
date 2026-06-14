# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified
- get_stats(): If there are no students in  the database.
- if a student has no mark
2) How you have accounted for this in your implementation
- used get_all_students() to return the list of students, and checked if it was empty. if empty, returned error message.
- default mark to 0 in create_student() and default mark to current mark or 0 in update_student()