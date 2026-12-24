# Tutorial 8: Resolution Refutation
Prove $Mortal(Socrates)$ from $\neg Human(x) \lor Mortal(x)$ and $Human(Socrates)$.
1. Negate goal: $\neg Mortal(Socrates)$.
2. Resolve with $\neg Human(x) \lor Mortal(x)$ using $\{x/Socrates\}$ → $\neg Human(Socrates)$.
3. Resolve with $Human(Socrates)$ → $\square$ (empty clause). **Theorem proved!**
