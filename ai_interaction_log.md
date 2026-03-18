1 Task: [Page Setup and Layout]
**Prompt:** "[I pasted the requirements to the task.]"
**AI Suggestion:** [streamlit run app.py is a terminal command, not something you’ll see written inside the app UI.Run it from the project folder in your terminal:d]
**My Modifications & Reflections:** [I asked the Success criteria: Running streamlit run app.py shows the correct title and the correct two-column layout. It is correct.]

2 Task: [Add a Task]
**Prompt:** "[I pasted the requirements to the task.Goal: Let the user add new tasks to the app.Requirements:
In the right column, add a task form with:
a task name input
a due date input
a priority selector with Low, Medium, and High
an Add Task button
Clicking Add Task must add a new task to the list.
If the task name is empty, the app should do nothing.]"
**AI Suggestion:** [Task 2 is already implemented in a
So your app already meets the Task 2 success criteria: entering a task name, due date, and priority, then clicking Add Task, adds the new task to the list. If the task name is blank, nothing happens.]
**My Modifications & Reflections:** [Everything worked perfectly I did not need to modify. I just asked the success criteria.]

3 Task: [Display and Filter Tasks]
 **Prompt:** "[Moving onto task 3 Display and Filter Tasks Goal: Show tasks clearly and allow the user to filter what is visible. I pasted the requirements to the task.]" 
 **AI Suggestion:** [Completed tasks are made visually distinct by prefixing them with [Completed] in the Task column:app.py (line 78)
So the Task 3 success criteria are met: tasks display in the required table format, and All, Active, and Completed change the visible rows correctly.] 
 **My Modifications & Reflections:** [Everything worked just fine.]

 4 Task: [Mark Complete and Clear Completed]
**Prompt:** "[Task 4: Mark Complete and Clear Completed
Goal: Let the user update task status and clear finished work. I pasted the requirements to the task.]"
**AI Suggestion:** [So the success criteria are met: users can mark tasks complete or incomplete, and Clear Completed removes all tasks whose Done value is checked.]
**My Modifications & Reflections:** [The code passed the success criteria.]

5 Task: [Delete Individual Tasks]
**Prompt:** "[Goal: Let the user remove one task at a time. I pasted the requirements to the task.]"
**AI Suggestion:** [So the Task 5 success criterion is met: clicking a delete button removes only the matching task.]
**My Modifications & Reflections:** [Everything worked as it allows me to delete individual tasks and whatnot.]

6 Task: [Save Data with JSON and Session State]
**Prompt:** "[Goal: Make the to-do list persist correctly while the app is running and after it restarts. I pasted the requirements to the task.]"
**AI Suggestion:** [persist across reruns and app restarts, and the app still starts safely if todos.json is missing or invalid.]
**My Modifications & Reflections:** [The code worked without any errors.]
