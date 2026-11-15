# SLAM

**Level:** Advanced  ·  **Stage 7:** Robots, Games & Many Agents

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic probabilistic AI, mostly outside machine learning: the estimation back end (filters, factor graphs, least squares) learns nothing from data, while modern front ends sometimes use learned feature detectors or place recognisers to supply the measurements.

> SLAM is the chicken-and-egg problem of a robot in an unknown place: to know where it is, it needs a map, and to build the map, it needs to know where it is. The answer is to estimate both together as one probabilistic inference problem. Modern systems write every odometry step and every landmark sighting as a constraint in a graph, then solve a big least-squares problem that bends the whole trajectory and map into the most consistent shape. The moment that makes it all work is the loop closure: recognising a place you've been before.

## The intuition
You wake up in a huge, dark museum you've never visited. You have a notebook and you can count your steps. You walk 10 steps, see a statue, and write "statue, 2 steps to my left". Walk 15 more, see a fountain, write it down. Your step counting is a bit sloppy, so after an hour your notebook map is warped: corridors that should be straight curve, and the hallway you think is at the north end is really further east.

Then you walk around a corner and see... the same statue. "I know this statue! I'm back where I was 50 minutes ago." That one realisation tells you exactly how much your step counting drifted around the loop. You can go back through your notebook and nudge every entry a little so the loop closes neatly. The whole map snaps into shape.

That is SLAM: **Simultaneous Localization And Mapping**. Localisation means knowing where you are. Mapping means knowing where things are. You do both at once, because each depends on the other.

Tiny example with numbers. You walk east and count 5 m, then 5 m, then 5 m, so you believe you're at 15 m. At 0 m you'd seen a lamp post 3 m ahead (so at 3 m). Now you see the same lamp post 11.4 m *behind* you, which puts you at about $3 + 11.4 = 14.4$ m. Your steps say 15, the lamp says 14.4. If you trust every measurement equally, the 0.6 m of disagreement gets shared out over all five of them (three walking legs, two lamp sightings), about 0.12 m each. Each leg shrinks to 4.88 m and you end up believing you're at roughly 14.64 m. That's exactly what the least-squares math does, only with thousands of constraints.

## Core notes
- **State:** robot poses $x_t$ plus map $m$ (landmark positions, or an occupancy grid, or a point cloud).
- **Motion model** $p(x_t\mid x_{t-1},u_t)$: odometry or IMU, drifts without bound on its own.
- **Measurement model** $p(z\mid x_t, m)$: lidar, camera, sonar; relates poses to the map.
- **Online vs full SLAM:** filter the latest pose only, or smooth the whole trajectory.
- **Loop closure** is what bounds drift. Without it, SLAM is just fancy odometry.
- **Data association** (which landmark did I just see?) is the hardest practical part; one wrong match can fold the map.
- Filter-based: EKF-SLAM ($O(N^2)$), FastSLAM (particles). Graph-based: factor graphs + sparse least squares, the modern default.
- **Sensors define flavours:** visual SLAM (ORB-SLAM), visual-inertial (VINS, OKVIS), lidar SLAM (LOAM, Cartographer).
- Gauge freedom: the whole map can shift or rotate without changing any measurement, so you must anchor (fix) the first pose.

## The math
**Factorisation of the full posterior.** With a Markov motion model and conditionally independent measurements:
$$
p(x_{0:T},m\mid z,u)\ \propto\ p(x_0)\prod_{t=1}^{T}p(x_t\mid x_{t-1},u_t)\prod_{k}p(z_k\mid x_{t_k},m_{j_k}).
$$

**MAP as least squares.** With Gaussian noise, $p(z\mid\cdot)\propto\exp(-\tfrac12\|h(\cdot)-z\|^2_{\Sigma})$, so maximising the posterior is minimising
$$
\theta^\star=\arg\min_{\theta}\ \sum_{i}\big\|f_i(\theta)-z_i\big\|^2_{\Sigma_i},\qquad \|e\|^2_{\Sigma}=e^\top\Sigma^{-1}e,
$$
where $\theta=(x_{0:T},m)$ and each factor $f_i$ touches only two or three variables.

**Gauss-Newton step.** Linearise $f_i(\theta+\Delta)\approx f_i(\theta)+J_i\Delta$ and solve
$$
\Big(\sum_i J_i^\top\Sigma_i^{-1}J_i\Big)\Delta=-\sum_i J_i^\top\Sigma_i^{-1}\big(f_i(\theta)-z_i\big).
$$
The left matrix $H$ is the information matrix. It's sparse because each $J_i$ has only a few non-zero blocks, which is why SLAM with millions of variables is solvable.

**EKF-SLAM cost.** The state is $[x;\ m_1;\dots;m_N]$ with a dense $(3+2N)\times(3+2N)$ covariance in 2-D, so each update costs $O(N^2)$.

**1-D linear case** (the code below). Odometry gives $x_{t+1}-x_t=d_t$ and a sighting gives $l_j-x_t=z$. Stacking rows with weights $1/\sigma$ gives a linear system $A\theta\approx b$ solved in one shot by $\theta=(A^\top A)^{-1}A^\top b$.

## Run the code
```bash
pip install numpy
python slam.py
```

## Check yourself
<details><summary>Why is SLAM harder than localisation with a known map or mapping with known poses?</summary>

Each of those alone is a standard estimation problem. In SLAM, errors in the pose corrupt the landmark estimates and vice versa, so the landmark estimates become correlated through the shared trajectory. You can't treat them independently, and you have to estimate everything jointly. Data association is also harder because the map you'd match against is itself uncertain.
</details>

<details><summary>Why did the field move from EKF-SLAM to graph-based smoothing?</summary>

EKF-SLAM keeps a dense covariance, so updates are $O(N^2)$, and it linearises each measurement once at the estimate available at that time and never revisits it, which makes it overconfident and inconsistent. Graph-based SLAM keeps the whole problem, so it can relinearise as estimates improve, and its information matrix is sparse, so sparse Cholesky solves huge problems fast. Incremental solvers like iSAM2 made it real-time.
</details>

<details><summary>What happens with a false loop closure and how do you guard against it?</summary>

A wrong loop closure is a confident constraint saying two distant places are the same, and under Gaussian least squares the optimiser bends the map to satisfy it, folding corridors on top of each other. Guards: geometric verification (RANSAC on feature matches, scan-match fitness), requiring temporal consistency across several frames, robust kernels (Huber, Cauchy), switchable constraints or max-mixture models that can switch a factor off, and outlier-robust solvers like graduated non-convexity.
</details>

<details><summary>What does FastSLAM factor, and why does it help?</summary>

Given the full robot trajectory, landmark positions are conditionally independent of each other. So FastSLAM samples trajectories with a particle filter and attaches $N$ independent 2×2 EKFs to each particle, instead of one dense $2N\times2N$ covariance. Updates cost $O(M\log N)$ with a tree structure for $M$ particles. The weakness is particle depletion over long loops.
</details>

<details><summary>Is SLAM machine learning?</summary>

The classic back end isn't. It's Bayesian inference and least-squares optimisation over models written by hand (motion and sensor models). Nothing is fitted to a training set. Learning enters at the front end in many modern systems: learned keypoints and descriptors, learned place recognition for loop closure, or learned depth for monocular cameras. Some end-to-end learned SLAM systems exist, but production systems still run a geometric optimiser at the core.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.