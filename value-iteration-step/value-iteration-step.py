import numpy as np

def value_iteration_step(values, transitions, rewards, gamma):
    values = np.asarray(values, dtype=float)
    transitions = np.asarray(transitions, dtype=float)
    rewards = np.asarray(rewards, dtype=float)

    expected_next = transitions @ values
    action_values = rewards + gamma * expected_next
    new_values = np.max(action_values, axis=1)

    return new_values.tolist()
    
        
 
    
    
    
    pass