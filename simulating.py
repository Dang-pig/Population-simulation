import random as rd
import matplotlib.pyplot as plt
import seaborn as sb

def simulating(preyInitial, predatorInitial, preyReproductionRate, predatorReproductionRate, preyDeathRate, predatorDeathRate, successfulHuntingRate, preyProtectedRate, predatorStarvingDeathRate, maxCount, steps):
    preyCnt = preyInitial
    predatorCnt = predatorInitial
    preyHistory = [preyCnt]
    predatorHistory = [predatorCnt]

    print(f"Initial State: Prey = {preyCnt}, Predators = {predatorCnt}", flush=True)

    for step in range(steps):
        # Death
        ### Prey
        deathcnt = 0
        for i in range(preyCnt):
            if rd.random() < preyDeathRate:
                deathcnt += 1
        preyCnt -= deathcnt
        ### Predators
        deathcnt = 0
        for i in range(predatorCnt):
            if rd.random() < predatorDeathRate:
                deathcnt += 1
        predatorCnt -= deathcnt

        # Reproduction
        ### Prey
        i = 0
        newcnt = 0
        for i in range(preyCnt):
            if rd.random() < preyReproductionRate:
                newcnt += 1
        preyCnt += newcnt
        ### Predators
        for i in range(predatorCnt):
            if rd.random() < predatorReproductionRate:
                newcnt += 1
        predatorCnt += newcnt

        preyCnt = min(preyCnt, maxCount)
        predatorCnt = min(predatorCnt, maxCount)

        # Hunting
        deathcnt = 0
        for i in range(predatorCnt):
            if preyCnt > 0 and rd.random() < successfulHuntingRate and rd.random() < preyProtectedRate:
                preyCnt -= 1
            elif rd.random() < predatorStarvingDeathRate:
                deathcnt += 1
        predatorCnt -= deathcnt
        
        preyHistory.append(preyCnt)
        predatorHistory.append(predatorCnt)
        print(f"Step {step+1}: Prey = {preyCnt}, Predators = {predatorCnt}", flush=True)
    return preyHistory, predatorHistory

steps = 100
preyHistory, predatorHistory = simulating(
    preyInitial=50,
    predatorInitial=15,
    preyReproductionRate=0.24,
    predatorReproductionRate=0.18,
    preyDeathRate=0.03,
    predatorDeathRate=0.08,
    successfulHuntingRate=0.1,
    preyProtectedRate=0.8,
    maxCount=50,
    predatorStarvingDeathRate=0.1,
    steps=steps
)

# Static plotting
# plt.figure(figsize=(10, 6))
# #Two line plots in one figure
# sb.lineplot(x=range(steps+1), y=preyHistory, label='Prey Population')
# sb.lineplot(x=range(steps+1), y=predatorHistory, label='Predator Population')
# plt.xlabel('Time Steps')
# plt.ylabel('Population Count')
# plt.title('Predator-Prey Population Dynamics')
# plt.legend()
# plt.show()

# Live plotting
plt.ion()
fig, ax = plt.subplots(figsize=(10, 6))
line1, = ax.plot([], [], label='Prey Population')
line2, = ax.plot([], [], label='Predator Population')
ax.set_xlim(0, steps)
ax.set_ylim(0, max(max(preyHistory), max(predatorHistory)) + 10)
ax.set_xlabel('Time Steps')
ax.set_ylabel('Population Count')
ax.set_title('Predator-Prey Population Dynamics')
ax.legend()
for step in range(steps + 1):
    line1.set_data(range(step + 1), preyHistory[:step + 1])
    line2.set_data(range(step + 1), predatorHistory[:step + 1])
    plt.pause(0.1)
plt.ioff()
plt.show()
