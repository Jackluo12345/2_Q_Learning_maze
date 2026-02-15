from q_learning_brean import QLearningTable
from my_learning_network import Maze  


def update():
    for episode in range(50):
        observation = env.reset()

        while True:
            
            env.render()
            action = RL.choose_action(str(observation))
            observation_, reward, done = env.step(action) 
            RL.learn(str(observation), action, reward, str(observation_))
            observation = observation_
            
            
            if done:
                break

    print('game over')
    env.destroy()

if __name__ == "__main__":
    env = Maze()
    RL = QLearningTable(actions=list(range(env.n_actions)))

    env.after(50, update)
    env.mainloop()