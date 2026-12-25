"""Creates the homework data files (seeded, so rerunning gives the same data)."""
import os, numpy as np, scipy.io, openpyxl
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
r = np.random.default_rng(2004)

day = np.arange(1, 366, 5)
E = 24 + 7*np.cos(2*np.pi/365*(day - 200)) + r.normal(0, 1.6, day.size)
np.savetxt(os.path.join(D, "energy_data.csv"), np.c_[day, E.round(2)], delimiter=",",
           fmt=["%d", "%.2f"], header="day,energy_kWh", comments="")

t = np.arange(0, 180.5, 0.5)
V = 4.2 - 0.25*(1 - np.exp(-t/8)) - 0.0028*t - 0.9*np.exp((t - 180)/12) + r.normal(0, 0.004, t.size)
scipy.io.savemat(os.path.join(D, "BatteryData.mat"), {"t": t, "V": V.round(4)})

wb = openpyxl.Workbook(); wb.remove(wb.active)
for k, (base, surge) in enumerate([(165, 25), (195, 60), (150, 120)], 1):
    ws = wb.create_sheet(f"Ride {k}"); ws.append(["time_s", "power_W"])
    s = np.arange(1, 1801)
    P = base + surge*np.clip(np.sin(2*np.pi*s/300), 0, None) + r.normal(0, 14, s.size)
    for a, b in zip(s, np.clip(P, 0, None)):
        ws.append([int(a), int(round(b))])
wb.save(os.path.join(D, "RideData.xlsx"))

t = np.arange(0.25, 6.01, 0.25)
V = 9*(1 - np.exp(-t/1.6)) + r.normal(0, 0.06, t.size)
scipy.io.savemat(os.path.join(D, "CapacitorData.mat"), {"t": t, "V": V.round(3)})

t = np.arange(0, 20.5, 0.5)
def height(t):   # accelerate 4 s at 0.5 m/s^2, cruise 12 s, brake 4 s
    return np.where(t < 4, 0.25*t**2, np.where(t < 16, 4 + 2*(t - 4), 28 + 2*(t - 16) - 0.25*(t - 16)**2))
y = height(t) + r.normal(0, 0.01, t.size)
np.savetxt(os.path.join(D, "elevator.csv"), np.c_[t, y.round(3)], delimiter=",",
           fmt=["%.1f", "%.3f"], header="time_s,height_m", comments="")
print("data written")
