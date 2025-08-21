import random

rooms = {

    'A': random.choice(['Clean', 'Dirty']),

    'B': random.choice(['Clean', 'Dirty']),

    'C': random.choice(['Clean', 'Dirty']),

    'D': random.choice(['Clean', 'Dirty'])

}

agent_position = random.choice(['A', 'B', 'C', 'D'])

def display_state():

    print(f"Agent is in Room {agent_position}")

    for room, status in rooms.items():

        print(f"Room {room}: {status}")

    print()

def vacuum_agent():

    global agent_position

    steps = 0

    cleaned_rooms = set()

    room_order = ['A', 'B', 'C', 'D']

    while len(cleaned_rooms) < 4:

        display_state()

        

        if rooms[agent_position] == 'Dirty':

            print(f"🧹 Cleaning Room {agent_position}")

            rooms[agent_position] = 'Clean'

            cleaned_rooms.add(agent_position)

        else:

            print(f"✅ Room {agent_position} is already clean.")

            cleaned_rooms.add(agent_position)

        

        if len(cleaned_rooms) < 4:

            current_index = room_order.index(agent_position)

            found_next = False

            for i in range(1, 5):  

                next_index = (current_index + i) % 4

                next_room = room_order[next_index]

                if next_room not in cleaned_rooms:

                    agent_position = next_room

                    found_next = True

                    break

            

            if not found_next:

                break

        steps += 1

        print(f"Step {steps} complete.\n")

    print("🎉 All rooms are clean!")

    display_state()

vacuum_agent()





