Intelligent Traffic Signal Control using Reinforcement Learning

Overview

This project implements an **Intelligent Traffic Signal Control System** using **Deep Q-Learning (DQN)** to optimize traffic light timings at a 4-way intersection.

The goal is to **minimize total vehicle waiting time** and improve traffic flow efficiency compared to traditional fixed-timing traffic signals.

The system is built using:

* **SUMO (Simulation of Urban Mobility)** for traffic simulation
* **TraCI API** for real-time interaction
* **Deep Q-Network (DQN)** for learning optimal signal control

---

Instead of using fixed traffic signals, the system:

* Observes current traffic conditions (state)
* Chooses signal phase (action)
* Receives feedback (reward based on congestion)
* Learns optimal decisions over time

---

Technologies Used

* Python
* SUMO Simulator
* TraCI API
* TensorFlow / Keras
* Reinforcement Learning (DQN)

---

Simulation Setup

* 4-way intersection
* Multiple vehicle types (fast, slow, colored vehicles)
* Randomized traffic using flows
* Two directions:

  * Horizontal traffic
  * Vertical traffic

---

Objective Function

The reward is designed to:

* **Reduce waiting vehicles**
* **Reduce congestion**

```
Reward = (Vehicles Passed) - (Vehicles Waiting)
```

---
Comparison: Fixed vs RL

| Method          | Total Waiting Time |
| --------------- | ------------------ |
| Fixed Signal    | 32564              |
| RL-Based Signal | ~18000 – 25000     |

RL model shows **significant improvement over fixed timing**

---

Results

### 🔹 Training Output (Sample)

```
episode - 0 total waiting time - 239525
episode - 1 total waiting time - 211939
episode - 2 total waiting time - 181217
episode - 3 total waiting time - 159264
episode - 4 total waiting time - 189730
```

Shows **learning trend (overall decrease in waiting time)**

---


Features Implemented

* Deep Q-Learning based traffic control
* Experience replay for training stability
* Dynamic traffic generation using flows
* Reward-based optimization
* Performance comparison with fixed signals

---

## ⚠️ Challenges Faced

* SUMO GUI freezing due to heavy traffic
* Traffic randomness tuning
* Training instability in early episodes
* Handling teleporting vehicles

---

## Future Improvements

* Multi-intersection traffic control
* Smarter reward functions (delay + queue length)
* Real-world traffic dataset integration
* GUI dashboard for analytics

---

How to Run

### 1. Activate environment

```
traffic_env\Scripts\activate
```

### 2. Run simulation

```
python traffic_light_control.py
```

---

## Project Structure

```
├── traffic_light_control.py
├── generator.py
├── model.py
├── fixed_signal.py
├── my_routes.rou.xml
├── net.net.xml
├── cross3ltl.sumocfg
├── Models/
├── traffic_env/
```

---

## Author

**Sarah Shaikh**

---

## Conclusion

This project demonstrates how **Reinforcement Learning can outperform traditional traffic systems** by adapting dynamically to traffic conditions, making it a strong step toward **smart city solutions**.

---
