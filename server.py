import grpc
from concurrent import futures
import todo_pb2
import todo_pb2_grpc
import time
import threading

class TodoService(todo_pb2_grpc.TodoServiceServicer):
    def __init__(self):
        self.tasks = {}
        self.next_id = 1
    
    def AddTask(self, request, context):
        """Add a new task"""
        task = todo_pb2.Task(
            id=self.next_id,
            title=request.title,
            description=request.description,
            completed=False,
            pomodoros_completed=0,
            pomodoros_target=request.pomodoros_target if request.pomodoros_target > 0 else 1
        )
        self.tasks[self.next_id] = task
        self.next_id += 1
        return todo_pb2.AddTaskResponse(task=task)
    
    def GetTask(self, request, context):
        """Get a specific task"""
        if request.id in self.tasks:
            return self.tasks[request.id]
        else:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details('Task not found')
            return todo_pb2.Task()
    
    def ListTasks(self, request, context):
        """Show all tasks"""
        tasks = list(self.tasks.values())
        return todo_pb2.ListTasksResponse(tasks=tasks)
    
    def UpdateTask(self, request, context):
        """Update an existing task"""
        if request.id in self.tasks:
            task = self.tasks[request.id]
            task.title = request.title if request.title else task.title
            task.description = request.description if request.description else task.description
            task.completed = request.completed
            if request.pomodoros_target > 0:
                task.pomodoros_target = request.pomodoros_target
            return task
        else:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details('Task not found')
            return todo_pb2.Task()
    
    def DeleteTask(self, request, context):
        """Delete a task"""
        if request.id in self.tasks:
            del self.tasks[request.id]
            return todo_pb2.StatusResponse(
                success=True,
                message='Task deleted successfully'
            )
        else:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details('Task not found')
            return todo_pb2.StatusResponse(
                success=False,
                message='Task not found'
            )
    
    def StartPomodoro(self, request, context):
        """Start a pomodoro session"""
        if request.task_id not in self.tasks:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details('Task not found')
            return todo_pb2.PomodoroResponse(
                success=False,
                message='Task not found',
                pomodoros_completed=0,
                pomodoros_remaining=0
            )
        
        task = self.tasks[request.task_id]
        
        task.pomodoros_completed += 1
        
        if task.pomodoros_completed >= task.pomodoros_target:
            task.completed = True
        
        remaining = task.pomodoros_target - task.pomodoros_completed
        
        return todo_pb2.PomodoroResponse(
            success=True,
            message=f'Pomodoro completed! ({task.pomodoros_completed}/{task.pomodoros_target})',
            pomodoros_completed=task.pomodoros_completed,
            pomodoros_remaining=remaining if remaining > 0 else 0
        )

def serve():
    """Start the server"""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    todo_pb2_grpc.add_TodoServiceServicer_to_server(TodoService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print('🚀 Server started on port 50051')
    print('📝 Todo App with Pomodoro Timer Ready!')
    server.wait_for_termination()

if __name__ == '__main__':
    serve()