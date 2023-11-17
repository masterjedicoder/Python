import random

# 1. random(): 
# This function returns a random floating number between 0 and 1. The returned value is inclusive of 0 and exclusive of 1.
random_float = random.random()


# 2. randint(a, b): 
# This function returns a random integer between the two arguments, a and b, inclusive.
random_int = random.randint(1, 10)


# 3. uniform(a, b): 
# This function returns a random floating number between the two arguments, a and b, inclusive.
random_uniform = random.uniform(1, 10)


# 4. randrange(start, stop, step): 
# This function returns a randomly selected element from the range created by start, stop and step arguments. The returned value is inclusive of start and exclusive of stop.
random_range = random.randrange(1, 10, 2)


# 5. choice(seq): 
# This function returns a random element from the non-empty sequence passed as an argument.
random_choice = random.choice([1, 2, 3, 4, 5])


# 6. shuffle(seq): 
# This function shuffles the sequence passed as an argument in place. It doesn't return anything.
seq = [1, 2, 3, 4, 5]
random.shuffle(seq)


# 7. sample(population, k): 
# This function returns a list containing k unique elements chosen from the population sequence. The returned elements are in the order they were picked.
random_sample = random.sample([1, 2, 3, 4, 5], 3)


# 8. choices(population, weights=None, *, cum_weights=None, k=1): 
# This function returns a list with a randomly selection of k elements from the population. The elements are not necessarily unique.
random_choices = random.choices([1, 2, 3, 4, 5], k=3)


# 9. random.getstate(): 
# This function returns an object capturing the current internal state of the generator. This can be passed to setstate() to restore the state.
state = random.getstate()


# 10. random.setstate(state): 
# This function restores the internal state of the generator to what was previously captured by getstate().
random.setstate(state)


# 11. random.seed(a=None, version=2): 
# This function initializes the random number generator. If a is omitted or None, the current system time is used. If randomness sources are provided by the operating system, they are used instead of the system time.
random.seed(1)


# 12. random.getrandbits(k): 
# This function returns a Python integer with k random bits. This method is supplied with the MersenneTwister generator and some other generators may also provide it as an optional part of the API.
random_bits = random.getrandbits(5)


# 13. random.gauss(mu, sigma): 
# This function returns a random floating point number representing a Gaussian distribution with mean mu and standard deviation sigma.
random_gauss = random.gauss(0, 1)


# 14. random.betavariate(alpha, beta): 
# This function returns a random floating point number representing a Beta distribution with parameters alpha and beta.
random_beta = random.betavariate(1, 1)


# 15. random.expovariate(lambd): 
# This function returns a random floating point number representing an Exponential distribution with parameter lambd.
random_expo = random.expovariate(1/5)


# 16. random.gammavariate(alpha, beta): 
# This function returns a random floating point number representing a Gamma distribution with parameters alpha and beta.
random_gamma = random.gammavariate(1, 1)


# 17. random.lognormvariate(mu, sigma): 
# This function returns a random floating point number representing a Log normal distribution with parameters mu and sigma.
random_lognorm = random.lognormvariate(1, 0.5)


# 18. random.normalvariate(mu, sigma): 
# This function returns a random floating point number representing a Normal distribution with parameters mu and sigma.
random_normal = random.normalvariate(0, 1)


# 19. random.vonmisesvariate(mu, kappa): 
# This function returns a random floating point number representing a von Mises distribution with parameters mu and kappa.
random_vonmises = random.vonmisesvariate(0, 1)


# 20. random.paretovariate(alpha): 
# This function returns a random floating point number representing a Pareto distribution with parameter alpha.
random_pareto = random.paretovariate(1)


# 21. random.weibullvariate(alpha, beta): 
# This function returns a random floating point number representing a Weibull distribution with parameters alpha and beta.
random_weibull = random.weibullvariate(1, 1)


# 22. random.triangular(low, high, mode): This function returns a random floating point number N such that low <= N <= high and with the specified mode between those bounds. The low and high bounds default to zero and one. The mode argument defaults to the midpoint between the bounds, giving a symmetric distribution.
random_triangular = random.triangular(1, 10)


# 23. random.SystemRandom(): This class uses the os.urandom() function for generating random numbers from sources provided by the operating system. Not available on all systems. Does not rely on software state, and sequences are not reproducible. Accordingly, the seed() and jumpahead() methods have no effect and are ignored. The getstate() and setstate() methods raise NotImplementedError if called.
sys_random = random.SystemRandom()
sys_random_number = sys_random.random()


# 24. random.seed(a=None, version=2): This function initializes the random number generator. If a is omitted or None, the current system time is used. If randomness sources are provided by the operating system, they are used instead of the system time.
random.seed(1)


# 25. random.getstate(): This function returns an object capturing the current internal state of the generator. This can be passed to setstate() to restore the state.
state = random.getstate()


# 26. random.setstate(state): This function restores the internal state of the generator to what was previously captured by getstate().
random.setstate(state)


# 27. random.getrandbits(k): This function returns a Python integer with k random bits. This method is supplied with the MersenneTwister generator and some other generators may also provide it as an optional part of the API.
random_bits = random.getrandbits(5)


# 28. Random(): This function returns a new random number generator whose methods generate random numbers.
r = random.Random()

# Now you can use the methods of the Random class through this object.
random_number = r.random()

# 29. jumpahead(n): This method is no longer available starting from Python 3.9. It used to alter the internal state of the generator to one that is likely far away. This was intended for parallel computing applications.
# r.jumpahead(10)

# 30. getrandbits(k): This method returns a Python integer with k random bits.
random_bits = r.getrandbits(5)