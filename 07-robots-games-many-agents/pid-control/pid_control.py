"""PID Control: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A mass on a slope: x'' = u - c*x' + d, where d is a constant pull (gravity)
def simulate(kp, ki, kd, setpoint=1.0, c=0.2, d=-0.5, dt=0.01, T=40.0):
    x, v = 0.0, 0.0
    integral, prev_x = 0.0, 0.0
    peak = 0.0
    for _ in range(int(T / dt)):
        error = setpoint - x
        integral += error * dt
        deriv = -(x - prev_x) / dt          # derivative on measurement: no kick
        prev_x = x
        u = kp * error + ki * integral + kd * deriv
        u = max(-10.0, min(10.0, u))        # actuator limit
        a = u - c * v + d
        v += a * dt
        x += v * dt
        peak = max(peak, x)
    overshoot = max(0.0, peak - setpoint)
    return x, overshoot

for name, gains in [("P   ", (4, 0, 0)), ("PI  ", (4, 0.5, 0)),
                    ("PD  ", (4, 0, 2.5)), ("PID ", (4, 1.5, 2.5))]:
    x, os_ = simulate(*gains)
    print(f"{name} kp,ki,kd={gains}  final x={x:.3f}  "
          f"error={1 - x:+.3f}  overshoot={os_:.3f}")
