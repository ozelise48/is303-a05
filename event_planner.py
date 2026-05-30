"""
Elise Osmun
IS 303 - A05

Description: This code adds events, finds events by date, checks conflicts, and finds the next upcoming event.

Input:
- event name
- event date
- event time

Processes:
    Event class
    - put into a dictionary so it can know it's name, date and time

    Calendar class
    - check for conflicts
    - collect events/add events to calendar
    - find next event

Outputs:
- display all events
- display any event conflicts
- display next event
"""

class Event:
    def __init__(self, name, time, date):
        self.name = name
        self.time = time
        self.date = date

    def __str__(self):
        return f"Event name: {self.name}, Time: {self.time}, Date: {self.date} "
    
class Calendar:
    def __init__(self):
        self.events_by_date = {}

    def add_event(self, event):
        if event.date not in self.events_by_date:
             self.events_by_date[event.date] = []
        self.events_by_date[event.date].append(event)
        print (f"Successfully added: {event.name}")

    def check_conflict(self, new_event):
        if new_event.date in self.events_by_date:
            for existing_event in self.events_by_date[new_event.date]:
                if existing_event.time == new_event.time:
                    print(f"There are already events scheduled on {new_event.date} at {new_event.time}!")
                    return True
        print (f"No conflicts found.")
        return False
    
    def find_events_by_date(self, date):
        if date in self.events_by_date:
            print(f"Events on {date}.")
            for event in self.events_by_date[date]:
                print(event)
        else:
            print(f"No events found on {date}.")
        
    def display_all_events(self):
        print("--- All Calendar Events ---")
        for date in self.events_by_date:
            for event in self.events_by_date[date]:
                print(event)
        
    def find_next_event(self):
        if not self.events_by_date:
            print("The calendar is empty.")
            return
        all_dates = sorted(self.events_by_date.keys())
        next_date = all_dates[0]
        next_event = self.events_by_date[next_date][0]
        print(f"The next upcoming event is: {next_event}")

    def __str__(self):
        total_events = 0
        for date in self.events_by_date:
            total_events += len(self.events_by_date[date])
        return f"Calendar contains {total_events} scheduled event(s)."
    

# main flow
if __name__ == "__main__":
    print("--- Testing Event Planner App ---")

    my_calendar = Calendar()
    
    event1 = Event("Python Programming Class", "09:00 AM", "2026-10-31")
    event2 = Event("Halloween Party", "07:00 PM", "2026-10-31")
    event3 = Event("Dentist Appointment", "02:00 PM", "2026-11-04")
    event4 = Event("Duplicate Meeting", "09:00 AM", "2026-10-31")

    print("\n--- Testing Calendar String Representation ---")
    print(my_calendar) 

    print("\n--- Adding Events ---")
    my_calendar.add_event(event1)
    my_calendar.add_event(event2)
    my_calendar.add_event(event3)

    print("\n--- Testing Conflict Check ---")
    my_calendar.check_conflict(event4) 

    print("\n--- Testing Find Events By Date ---")
    my_calendar.find_events_by_date("2026-10-31")

    print("\n--- Testing Find Next Event ---")
    my_calendar.find_next_event()

    print("\n--- Testing Display All Events ---")
    my_calendar.display_all_events()
    
    print("\n--- Testing Updated Calendar String Representation ---")
    print(my_calendar)