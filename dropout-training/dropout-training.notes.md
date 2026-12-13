rng = rng if isinstance(rng, np.random.Generator) else np.random.default_rng(0)

isinstance(): gives back True or False(True if rng = np.random.Generator)

np.random.default_rng(0): gives a seed of 0(it is reproducible)