# PID Control

**Level:** Beginner  ·  **Stage 7:** Robots, Games & Many Agents

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI and control theory, outside machine learning: a PID controller is a fixed formula with three hand-tuned gains, and nothing in it is learned from data.

> A PID controller looks at the gap between where a system is and where you want it, then pushes with three terms: one proportional to the gap now, one to the gap piled up over time, and one to how fast the gap is changing. Three numbers to tune, no model of the world required, and it runs most of the thermostats, drones, cruise controls and robot joints on the planet.

## The intuition
You're in the shower and the water is cold. You crank the hot tap a lot, because the water is very far from what you want. As it warms up you turn the tap less. That's the **P** part: push in proportion to how wrong things are.

Now picture an old building where the water never quite gets warm enough. You set the tap "just right" but the pipes lose heat, so it sits a little cold forever. A patient person notices "it's been slightly cold for a whole minute" and nudges the tap a bit more. That memory of past error is the **I** part.

Finally, you feel the water suddenly getting hot fast. Before it scalds you, you ease off, even though it isn't too hot *yet*. Reacting to how fast the error is changing is the **D** part.

Put together, the controller's push is

$$u = K_p \cdot \text{error} + K_i \cdot (\text{sum of past errors}) + K_d \cdot (\text{rate of change of error}).$$

Tiny example with numbers. You want the water at 40 °C, it's at 30 °C, it was 28 °C one second ago, and over the last few seconds the errors added up to 25 degree-seconds. With $K_p = 0.5$, $K_i = 0.1$, $K_d = 1.0$:

- P: $0.5 \times 10 = 5$
- I: $0.1 \times 25 = 2.5$
- D: the error went from 12 to 10, so it changes at $-2$ per second; $1.0 \times (-2) = -2$

Total push $u = 5 + 2.5 - 2 = 5.5$ units of "open the hot tap". The D term is already braking because the temperature is rising quickly.

That's the whole idea. The hard part, honestly, is choosing the three numbers.

## Core notes
- Error $e = r - y$: setpoint (reference) minus measurement.
- **P** reacts to the present. More $K_p$ means faster response, more overshoot, and (for plants without an integrator) a leftover steady-state error that shrinks as $1/K_p$ but never reaches zero.
- **I** reacts to the past. It removes steady-state error, but too much causes slow oscillation and overshoot.
- **D** reacts to the predicted future. It damps oscillation and reduces overshoot, but it amplifies sensor noise.
- Common subsets: P (simple position loops), PI (by far the most common in industry: flow, temperature, speed), PD (when the plant already integrates, like position from velocity).
- Discrete form: run at a fixed sample time $\Delta t$; integral becomes a running sum, derivative a finite difference.
- **Windup:** when the actuator saturates, the integral keeps growing and causes a big overshoot later. Clamp it or stop integrating while saturated.
- **Derivative kick:** differentiate the measurement, not the error, so a setpoint jump doesn't produce a huge spike.
- Cascaded PID is standard in drones and robot arms: an outer position loop feeds an inner velocity or attitude loop that runs faster.

## The math
**Continuous law and transfer function.**
$$
u(t)=K_p e(t)+K_i\int_0^t e(\tau)\,d\tau+K_d\frac{de}{dt},\qquad C(s)=K_p+\frac{K_i}{s}+K_d s .
$$

**Why I removes steady-state error.** With plant $G(s)$, the error response to a step reference $1/s$ is $E(s)=\frac{1}{1+C(s)G(s)}\cdot\frac1s$. By the final value theorem,
$$
e_{ss}=\lim_{s\to0}\frac{1}{1+C(s)G(s)} .
$$
With P only and finite $G(0)$, $e_{ss}=1/(1+K_pG(0))\neq0$. With an integrator, $C(s)\to\infty$ as $s\to0$, so $e_{ss}=0$.

**Second-order example.** For a mass with friction, $G(s)=\frac{1}{s^2+cs}$ plus a constant disturbance. Under PD the closed-loop characteristic polynomial is
$$
s^2+(c+K_d)s+K_p=0,\qquad \omega_n=\sqrt{K_p},\qquad \zeta=\frac{c+K_d}{2\sqrt{K_p}},
$$
so $K_p$ sets speed and $K_d$ sets damping. Adding $K_i$ gives $s^3+(c+K_d)s^2+K_ps+K_i=0$, which by the Routh criterion is stable only if $(c+K_d)K_p>K_i$. Too much integral action destabilises the loop.

**Discrete form** (sample time $\Delta t$):
$$
u_k=K_pe_k+K_i\Delta t\sum_{j\le k}e_j-K_d\frac{y_k-y_{k-1}}{\Delta t}.
$$

## Run the code
```bash
python pid_control.py
```

## Check yourself
<details><summary>Why does a P-only controller leave a steady-state error, and how does the I term fix it?</summary>

At steady state the controller has to produce a non-zero output to hold the system against a load (gravity, heat loss). With P only, a non-zero output needs a non-zero error, so the system settles where $K_p e$ exactly balances the load, leaving $e = \text{load}/K_p$. The integral keeps accumulating as long as any error remains, so it can supply the holding force by itself while the error goes to zero. In transfer-function terms, the integrator puts a pole at $s=0$ and the final value theorem gives $e_{ss}=0$.
</details>

<details><summary>What is integrator windup and how do you prevent it?</summary>

When the actuator saturates (valve fully open, motor at max), the error stays large and the integral keeps growing even though the extra command does nothing. When the system finally catches up, the huge stored integral drives a big overshoot. Fixes: clamp the integral, stop integrating while the output is saturated (conditional integration), or back-calculate: feed the difference between commanded and saturated output back into the integrator.
</details>

<details><summary>Why differentiate the measurement instead of the error?</summary>

If the setpoint jumps, the error jumps, and its derivative is a huge spike that slams the actuator (derivative kick). Since $\dot e = \dot r - \dot y$ and the setpoint is usually piecewise constant, $-\dot y$ gives the same damping between setpoint changes without the spike.
</details>

<details><summary>Is a PID controller AI? Is it machine learning?</summary>

It's part of the toolkit of embodied AI: it's the low-level policy of a robot agent, mapping percepts (sensor readings) to actions (motor commands). It is not machine learning. The control law is fixed and the gains are chosen by a human or a tuning rule. Some systems use optimisation or RL to pick gains, but that's a separate layer around the PID, not the PID itself.
</details>

<details><summary>When would you replace PID with something else?</summary>

When several inputs and outputs are strongly coupled (use state feedback, LQR or MPC), when there are hard constraints to respect (MPC), when dead time dominates (Smith predictor or model-based control), or when the plant is strongly nonlinear across its operating range (gain scheduling or nonlinear control).
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.