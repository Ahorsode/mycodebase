import matplotlib.pyplot as plt
import json

SEATS_FILE = "seats.json"  # Update this path to your actual JSON file location

def show_3d_seating():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    seats = json.load(open(SEATS_FILE))["seats"]
    
    for i, row in enumerate(seats):
        for j, seat in enumerate(row):
            color = 'green' if seat['status'] == 0 else 'red'
            ax.scatter(i, j, 0, color=color, s=100)
            ax.text(i, j, 0.1, seat["name"], ha='center', fontsize=8)
    
    ax.set_xlabel('Row')
    ax.set_ylabel('Column')
    ax.set_zlabel('Height')
    ax.view_init(elev=45, azim=45)
    ax.set_title("3D Smart Classroom Seating - Valley View University, Accra, Ghana")
    plt.show()

