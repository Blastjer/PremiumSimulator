# PremiumSimulator

PremiumSimulator simulates insurance claims and calculates a premium based on the results of the simulations.

## Description

For a group with a certain number of members, with a certain number of exposures, and over the course of a certain number of years, a number of claims filed is sampled from a Poisson distribution, based on these numbers and the average number of annual claims filed per member. For each claim, the loss is sampled from a lognormal distribution, given an average loss and a coefficient of variation. The ultimate loss, frequency, and severity are then computed. This is done a certain number of times. From these simulations, the average frequency and severity are computed and used to compute the pure premium (frequency times severity). From this, the premium is calculated based on the pure premium and a target loss ratio. Additionally, the loss ratio required to cover a bad year (i.e. a year with an ultimate loss at the 95th percentile) is computed.

## Installation/Dependencies

This project requires NumPy and pandas. To install, just clone the repo.

```
$ git clone https://github.com/Blastjer/PremiumSimulator.git
```

## Usage

The parameters of the simulation can be inputted by the user, or default parameters may be used. The default parameters are chosen arbitrarily, without a particular field of insurance in mind. The seed for the simulation is fixed by default, so as to easily reproduce the demonstrated results (see below). The parameters are described as follows: 

```
options:
  -h, --help            show this help message and exit
  --num_members NUM_MEMBERS
                        number of members in the group
  --num_years NUM_YEARS
                        number of years under consideration
  --mean_annual_claims_per_member MEAN_ANNUAL_CLAIMS_PER_MEMBER
                        mean number of claims each member makes annually
  --mean_claim MEAN_CLAIM
                        mean value of a claim
  --claim_coef_of_var CLAIM_COEF_OF_VAR
                        coefficient of variation for the value of a claim
  --num_exposures NUM_EXPOSURES
                        number of exposures in the group
  --target_loss_ratio TARGET_LOSS_RATIO
                        target loss ratio
  --num_sims NUM_SIMS   number of times to simulate
  --use_random_seed     use a random seed instead of a fixed one
  --show_expected_values
                        show expected values and errors of the calculated quantities
```

Here is an example output, using default simulation parameters and ```--show_expected_values```:

```
$ python premium_sim.py --show_expected_values
       ultimate_loss     frequency      severity
count   10000.000000  10000.000000  10000.000000
mean    22486.722528      1.500932    149.841514
std      3262.577902      0.122883     18.190916
min     13002.769889      1.080000     96.294884
50%     22266.933265      1.500000    148.568068
95%     28185.731326      1.710000    181.179889
max     42352.775745      1.970000    263.060719
Pure premium: 224.90192368095552
Premium: 321.28846240136505
Loss ratio needed to cover a bad (95th percentile) year: 0.797928288880966

Expected Values:
Ultimate loss: 22500.0 (0.059011% error)
Frequency: 1.5 (0.062133% error)
Severity: 150 (0.105657% error)
Pure premium: 225.0 (0.043589% error)
Premium: 321.42857142857144 (0.043589% error)
```
