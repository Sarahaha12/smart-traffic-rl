from sumolib import checkBinary
import traci

if __name__ == "__main__":
    sumoBinary = checkBinary('sumo-gui')  # use 'sumo' if no GUI

    traci.start([sumoBinary, "-c", "cross3ltl.sumocfg", "--start"])

    step = 0
    total_waiting_time = 0

    while traci.simulation.getMinExpectedNumber() > 0 and step < 7000:
        traci.simulationStep()

        # Fixed cycle: 30 sec horizontal, 30 sec vertical
        cycle = step % 60

        if cycle < 30:
            traci.trafficlight.setPhase("0", 0)  # horizontal green
        else:
            traci.trafficlight.setPhase("0", 4)  # vertical green

        # Measure waiting time
        total_waiting_time += (
            traci.edge.getLastStepHaltingNumber('1si') +
            traci.edge.getLastStepHaltingNumber('2si') +
            traci.edge.getLastStepHaltingNumber('3si') +
            traci.edge.getLastStepHaltingNumber('4si')
        )

        step += 1

    print("Fixed Signal Total Waiting Time:", total_waiting_time)

    traci.close()