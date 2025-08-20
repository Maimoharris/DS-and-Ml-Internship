import matplotlib.pyplot as plt 
import matplotlib.patches as patches

enviromment={
    "Room 1":"Clean",
    "Room 2":"Dirty",
    "Room 3":"Clean",
    "Room 4":"Dirty",
}

room_position={
    "Room 1":(0,0),
    "Room 2":(0,1),
    "Room 3":(1,0),
    "Room 4":(1,1),
}

agent_index=0
rooms=list(enviromment.keys())

def reflex_agent(state):
    if state=="Dirty":
        return "Clean"
    else:
        return "Move"
    
def plot_enviroment(env,agent_pos,step):
    af,ax=plt.subplots()
    ax.set_xlim(0,2)
    ax.set_ylim(0,2)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(f"Step {step} Agent position: {rooms[agent_pos]}")

    for room,pos in room_position.items(): 
        x,y=pos
        color="green"
        if env[room]=="Dirty":
            color="red"
        else:
            color="green"
        ax.add_patch(patches.Rectangle((x,y),1,1,color=color,alpha=0.5))
        ax.text(x+0.5,y+0.5,room,ha='center',va='center',fontsize=12,color='black')

    agent_x,agent_y=room_position[rooms[agent_pos]]
    agent_patch=patches.Circle((agent_x+0.5,agent_y+0.5),0.2,color='blue',alpha=0.7)
    ax.add_patch(agent_patch)

    plt.pause(2)
    plt.close()

plt.ion() 
steps=8
for step in range(steps):
    current_room=rooms[agent_index]
    state=  enviromment[current_room]
    action=reflex_agent(state)

    plot_enviroment(enviromment, agent_index, step+1)
    if action=="Clean":
        enviromment[current_room]="Clean"
    else:
        agent_index=(agent_index+1)%len(rooms)
plt.ioff()
print("Simulation complete.")