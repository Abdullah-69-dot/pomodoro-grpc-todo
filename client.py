import grpc
import todo_pb2
import todo_pb2_grpc
import time
import sys
from datetime import datetime

def clear_screen():
    """Clear the screen"""
    print('\n' * 50)

def print_header():
    """Print app header"""
    print('=' * 50)
    print('🍅 Todo App with Pomodoro Timer 🍅')
    print('=' * 50)

def format_time(seconds):
    """Format time as MM:SS"""
    mins = seconds // 60
    secs = seconds % 60
    return f'{mins:02d}:{secs:02d}'

def pomodoro_timer(duration_minutes=25):
    """Pomodoro timer"""
    total_seconds = duration_minutes * 60
    
    print(f'\n🍅 Starting Pomodoro session ({duration_minutes} minutes)')
    print('Press Ctrl+C to cancel\n')
    
    try:
        for remaining in range(total_seconds, 0, -1):
            mins = remaining // 60
            secs = remaining % 60
            
            # Print remaining time
            sys.stdout.write(f'\r⏰ Time remaining: {mins:02d}:{secs:02d}')
            sys.stdout.flush()
            time.sleep(1)
        
        print('\n\n✅ Pomodoro completed! Well done! 🎉')
        print('💡 Take a 5-minute break')
        return True
        
    except KeyboardInterrupt:
        print('\n\n⚠️  Pomodoro cancelled')
        return False

def run():
    """Run the client"""
    channel = grpc.insecure_channel('localhost:50051')
    stub = todo_pb2_grpc.TodoServiceStub(channel)
    
    while True:
        print_header()
        print('\n📋 Main Menu:')
        print('1. Add new task')
        print('2. Show all tasks')
        print('3. Show task details')
        print('4. Update task')
        print('5. Delete task')
        print('6. 🍅 Start Pomodoro')
        print('7. Exit')
        
        choice = input('\n👉 Choose an option (1-7): ')
        
        try:
            if choice == '1':
                # Add task
                print('\n➕ Add New Task')
                print('-' * 30)
                title = input('📝 Task title: ')
                desc = input('📄 Task description: ')
                
                pomodoros = input('🍅 Number of pomodoros needed (default 1): ')
                pomodoros = int(pomodoros) if pomodoros.strip() else 1
                
                response = stub.AddTask(
                    todo_pb2.AddTaskRequest(
                        title=title,
                        description=desc,
                        pomodoros_target=pomodoros
                    )
                )
                
                print(f'\n✅ Task #{response.task.id} added successfully')
                print(f'   📝 Title: {response.task.title}')
                print(f'   🍅 Pomodoros needed: {response.task.pomodoros_target}')
                
            elif choice == '2':
                # Show all tasks
                response = stub.ListTasks(todo_pb2.ListTasksRequest())
                
                if not response.tasks:
                    print('\n❌ No tasks found')
                else:
                    print(f'\n📊 Task List ({len(response.tasks)} tasks):')
                    print('=' * 60)
                    
                    for task in response.tasks:
                        status = '✅' if task.completed else '⏳'
                        progress = f'{task.pomodoros_completed}/{task.pomodoros_target}'
                        
                        print(f'\n{status} Task #{task.id}: {task.title}')
                        print(f'   📄 {task.description}')
                        print(f'   🍅 Pomodoros: {progress}')
                        
                        if task.pomodoros_completed > 0:
                            percentage = (task.pomodoros_completed / task.pomodoros_target) * 100
                            bar_length = 20
                            filled = int(bar_length * task.pomodoros_completed / task.pomodoros_target)
                            bar = '█' * filled + '░' * (bar_length - filled)
                            print(f'   📈 Progress: [{bar}] {percentage:.0f}%')
                        
            elif choice == '3':
                # Show specific task
                task_id = int(input('\n🔍 Task ID: '))
                task = stub.GetTask(todo_pb2.GetTaskRequest(id=task_id))
                
                status = '✅ Completed' if task.completed else '⏳ In Progress'
                
                print(f'\n📋 Task Details #{task.id}')
                print('=' * 40)
                print(f'📝 Title: {task.title}')
                print(f'📄 Description: {task.description}')
                print(f'⚡ Status: {status}')
                print(f'🍅 Completed Pomodoros: {task.pomodoros_completed}')
                print(f'🎯 Target Pomodoros: {task.pomodoros_target}')
                print(f'⏱️  Remaining: {task.pomodoros_target - task.pomodoros_completed}')
                
            elif choice == '4':
                # Update task
                print('\n✏️  Update Task')
                print('-' * 30)
                task_id = int(input('🔢 Task ID: '))
                title = input('📝 New title (leave empty to keep): ')
                desc = input('📄 New description (leave empty to keep): ')
                completed = input('✅ Completed? (y/n): ').lower() == 'y'
                
                pomodoros = input('🍅 Number of pomodoros (leave empty to keep): ')
                pomodoros = int(pomodoros) if pomodoros.strip() else 0
                
                task = stub.UpdateTask(
                    todo_pb2.UpdateTaskRequest(
                        id=task_id,
                        title=title,
                        description=desc,
                        completed=completed,
                        pomodoros_target=pomodoros
                    )
                )
                print(f'\n✅ Task #{task.id} updated successfully')
                
            elif choice == '5':
                # Delete task
                task_id = int(input('\n🗑️  Task ID to delete: '))
                confirm = input('⚠️  Are you sure? (y/n): ')
                
                if confirm.lower() == 'y':
                    response = stub.DeleteTask(todo_pb2.DeleteTaskRequest(id=task_id))
                    if response.success:
                        print(f'\n✅ {response.message}')
                    else:
                        print(f'\n❌ {response.message}')
                else:
                    print('\n↩️  Deletion cancelled')
                    
            elif choice == '6':
                # Start Pomodoro
                print('\n🍅 Start Pomodoro Session')
                print('-' * 30)
                task_id = int(input('🔢 Task ID: '))
                
                # Check if task exists
                task = stub.GetTask(todo_pb2.GetTaskRequest(id=task_id))
                
                print(f'\n📝 Task: {task.title}')
                print(f'🍅 Current progress: {task.pomodoros_completed}/{task.pomodoros_target}')
                
                duration = input('\n⏱️  Pomodoro duration in minutes (default 25): ')
                duration = int(duration) if duration.strip() else 25
                
                input('\n✅ Press Enter to start...')
                clear_screen()
                
                # Run timer
                completed = pomodoro_timer(duration)
                
                if completed:
                    # Update pomodoro in server
                    response = stub.StartPomodoro(
                        todo_pb2.StartPomodoroRequest(
                            task_id=task_id,
                            duration_minutes=duration
                        )
                    )
                    
                    print(f'\n{response.message}')
                    if response.pomodoros_remaining > 0:
                        print(f'🎯 Remaining: {response.pomodoros_remaining} pomodoros')
                    else:
                        print('🎊 Congratulations! Task completed!')
                
            elif choice == '7':
                print('\n👋 Goodbye!')
                break
                
            else:
                print('\n❌ Invalid choice')
                
        except grpc.RpcError as e:
            print(f'\n❌ Error: {e.details()}')
        except ValueError:
            print('\n❌ Please enter a valid number')
        except Exception as e:
            print(f'\n❌ Unexpected error: {str(e)}')
        
        input('\n⏸️  Press Enter to continue...')
        clear_screen()

if __name__ == '__main__':
    try:
        run()
    except KeyboardInterrupt:
        print('\n\n👋 Application stopped')