import argparse
import numpy as np
import pandas as pd

num_members = 100
num_years = 1
mean_annual_claims_per_member = 1.5
mean_claim = 150
claim_coef_of_var = 1.5
num_exposures = 100
target_loss_ratio = 0.7
num_sims = 10000
np.random.seed(42)

parser = argparse.ArgumentParser()
parser.add_argument("--num_members", type=int, help="number of members in the group")
parser.add_argument("--num_years", type=int, help="number of years under consideration")
parser.add_argument("--mean_annual_claims_per_member", type=float, help="mean number of claims each member makes annually")
parser.add_argument("--mean_claim", type=float, help="mean value of a claim")
parser.add_argument("--claim_coef_of_var", type=float, help="coefficient of variation for the value of a claim")
parser.add_argument("--num_exposures", type=float, help="number of exposures in the group")
parser.add_argument("--target_loss_ratio", type=float, help="target loss ratio")
parser.add_argument("--num_sims", type=int, help="number of times to simulate")
parser.add_argument("--use_random_seed", action='store_true', help="use a random seed instead of a fixed one")
parser.add_argument("--show_expected_values", action='store_true', help="show expected values and errors of the calculated quantities")
args = parser.parse_args()

if args.num_members:
    num_members = args.num_members
if args.num_years:
    num_years = args.num_years
if args.mean_annual_claims_per_member:
    mean_annual_claims_per_member = args.mean_annual_claims_per_member
if args.mean_claim:
    mean_claim = args.mean_claim
if args.claim_coef_of_var:
    claim_coef_of_var = args.claim_coef_of_var
if args.num_exposures:
    num_exposures = args.num_exposures
if args.target_loss_ratio:
    target_loss_ratio = args.target_loss_ratio
if args.num_sims:
    num_sims = args.num_sims
if args.use_random_seed:
    np.random.seed()

ultimate_losses = []
frequencies = []
severities = []

num_claims_list = np.random.poisson(num_members * num_years * mean_annual_claims_per_member, num_sims)

# Compute the parameters of the lognormal distribution from mean_claim and claim_coef_of_var
loss_sigma2 = np.log(1 + claim_coef_of_var**2)
loss_mu = np.log(mean_claim) - loss_sigma2 / 2

for num_claims in num_claims_list:
    losses = np.random.lognormal(loss_mu, np.sqrt(loss_sigma2), num_claims)

    ultimate_loss = np.sum(losses)
    frequency = num_claims / num_exposures
    severity = ultimate_loss / num_claims

    ultimate_losses.append(ultimate_loss)
    frequencies.append(frequency)
    severities.append(severity)

d = {'ultimate_loss': ultimate_losses, 'frequency': frequencies, 'severity': severities}
sim_results = pd.DataFrame(data=d)

sim_summary = sim_results.describe(percentiles=[0.5, 0.95])
print(sim_summary)

mean_frequency = sim_summary.loc['mean', 'frequency']
mean_severity = sim_summary.loc['mean', 'severity']
pure_premium = mean_frequency * mean_severity
premium = pure_premium / target_loss_ratio

print(f"Pure premium: {pure_premium}")
print(f"Premium: {premium}")

bad_year_loss_ratio = pure_premium / (sim_summary.loc['95%', 'ultimate_loss'] / num_exposures)

print(f"Loss ratio needed to cover a bad (95th percentile) year: {bad_year_loss_ratio}")

if args.show_expected_values:
    expected_num_claims = num_members * num_years * mean_annual_claims_per_member
    expected_ultimate_loss = expected_num_claims * mean_claim
    expected_frequency = expected_num_claims / num_exposures
    expected_severity = mean_claim
    expected_pure_premium = expected_frequency * expected_severity
    expected_premium = expected_pure_premium / target_loss_ratio

    mean_ultimate_loss = sim_summary.loc['mean', 'ultimate_loss']

    ultimate_loss_error = np.abs(mean_ultimate_loss - expected_ultimate_loss) / expected_ultimate_loss
    frequency_error = np.abs(mean_frequency - expected_frequency) / expected_frequency
    severity_error = np.abs(mean_severity - expected_severity) / expected_severity
    pure_premium_error = np.abs(pure_premium - expected_pure_premium) / expected_pure_premium
    premium_error = np.abs(premium - expected_premium) / expected_premium

    print()
    print("Expected Values:")
    print(f"Ultimate loss: {expected_ultimate_loss} ({ultimate_loss_error:%} error)")
    print(f"Frequency: {expected_frequency} ({frequency_error:%} error)")
    print(f"Severity: {expected_severity} ({severity_error:%} error)")
    print(f"Pure premium: {expected_pure_premium} ({pure_premium_error:%} error)")
    print(f"Premium: {expected_premium} ({premium_error:%} error)")
