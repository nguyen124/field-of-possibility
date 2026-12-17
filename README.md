# The Field of Possibility

A speculative hypothesis by Hai Nguyen, with an interactive 3D simulation.

Beneath the four dimensions of spacetime there is a level of reality where distance does not exist, called here the C-dimension. A field lives in it, called the Field of Possibility, or C-field. (The idea was first called the Field of Consciousness; the label C is kept.)

This is a working hypothesis, not established physics.

## Contents

- [`paper.md`](paper.md): the hypothesis, its postulates, mathematical form, predictions and open problems
- [`simulation/index.html`](simulation/index.html): the simulation, in one file

## Run the simulation

Download the repository and open `simulation/index.html` in a browser with WebGL. There is nothing to build. It loads Three.js 0.160.0 and a font from the web, so it needs an internet connection.

| Scene | What it shows |
| --- | --- |
| Entangled pair | Singlet-state correlations at any detector angle, with light crossing later |
| Double slit | Waves from two slits interfering, with photons landing one dot at a time |
| H + H reaction | Two hydrogen atoms bonding, using a simplified Heitler-London model |

## What the simulation does not show

- It uses standard quantum mechanics and simplified chemistry. It is an illustration of the hypothesis, not evidence for it.
- The collapse terms in the paper (λ0 and κ) are not simulated.
- The bias slider in the entangled-pair scene deliberately breaks the paper's no-signalling rule (Postulate 4), to show why the rule is needed.
- The field has no space or time in the paper. Its shape and position on screen are only a way to draw it.
- The energy curves are fitted approximations, and the same-spin curve is rough.

## License

GPL-3.0. See [`LICENSE`](LICENSE).
