from queue import Queue
import uuid
import time

class Request:
    def __init__(self, number_request):
        self.number_request = number_request
        self.my_uuid = f"Request-{uuid.uuid4()}"

    def __str__(self):
        return f"Request #{self.number_request} ({self.my_uuid})"
        

class ApplicationsQueue: 
        def __init__(self):
            self.requests = Queue()
            self.counter = 1

        def generator_request(self):
            request = Request(self.counter)
            self.counter += 1
            self.requests.put(request)
            print(f"Created: {request}")



        def process_request(self):
            if not self.requests.empty():
                print(f"Queue size remaining: {self.requests.qsize()}")
                current_request = self.requests.get()
                print(f"{current_request} application processed")
                print(f"Queue size remaining: {self.requests.qsize()}")
            else:
                print("Queue is empty")



        def main_cycle(self):
            while True:
                user_input = input("Press 'Enter' to continue or press 'q' and 'enter' to quit: ")

                if user_input.lower() == 'q':
                    print("Exit from the program")
                    break 
                
                self.generator_request()
                time.sleep(0.5)
                self.process_request()
                
                

if __name__ == "__main__":
     queue_app = ApplicationsQueue()
     queue_app.main_cycle()



